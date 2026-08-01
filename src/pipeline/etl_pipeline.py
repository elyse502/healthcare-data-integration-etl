from pathlib import Path
from src.extract.factory import ExtractorFactory
from src.profiling.profiler import DataProfiler
from src.transform.standardizer import DataStandardizer
from src.transform.cleaners import DataCleaner
from src.validate.validator import DataValidator
from src.validate.report import ValidationReport
from src.database.connection import SessionLocal
from src.load.loader import DataLoader
from src.logging.logger import logger
from src.pipeline.context import PipelineContext
from src.load.run_repository import ETLRunRepository
from src.database.models import RejectedRecord
from src.load.rejected_repository import RejectedRecordRepository
from src.utils.json import row_to_json


class ETLPipeline:
    """Coordinates the ETL workflow."""
    def __init__(self):
        self.profiler = DataProfiler()
        self.standardizer = DataStandardizer()
        self.cleaner = DataCleaner()
        self.validator = DataValidator()
        
    def _extract(self, source: Path):
        """Extract data from the provided source."""
        logger.info("Starting extraction")
        extractor = ExtractorFactory.create(source)
        dataframe = extractor.extract(source)
        logger.info(
            "Extracted %s records",
            len(dataframe),
        )

        return dataframe
    
    def _profile(self, dataframe):
        """Generate dataset profile."""
        profile = self.profiler.profile(dataframe)

        logger.info(
            "Dataset Profile: %s",
            profile,
        )
    
    def _transform(
        self,
        dataframe,
        source_system: str,
    ):
        """Apply transformation rules."""
        logger.info("Standardizing columns")
        dataframe = self.standardizer.standardize(
            dataframe,
            source_system=source_system,
        )

        logger.info("Cleaning gender values")
        dataframe = self.cleaner.clean_gender(
            dataframe,
        )

        logger.info("Normalizing dates")
        dataframe = self.cleaner.clean_date_of_birth(
            dataframe,
        )

        return dataframe
    
    def _validate(self, dataframe):
        """Validate transformed data."""
        logger.info("Running validation")
        result = self.validator.validate(dataframe)
        ValidationReport.log(result.report)

        return result
    
    def _load(
        self,
        dataframe,
        context: PipelineContext,
    ):
        """Load validated data into PostgreSQL."""
        loader = DataLoader(context.session)
        logger.info("Loading records")
        loader.load(dataframe)
        logger.info(
            "Loaded %s records into PostgreSQL.",
            len(dataframe),
        )
        
    def _save_rejected_records(
        self,
        validation,
        source_system: str,
        context: PipelineContext,
    ) -> None:
        """Persist invalid records produced during validation."""
        issues_by_row = {}

        for issue in validation.issues:
            issues_by_row.setdefault(
                issue.row_index,
                [],
            ).append(issue.message)
            
        rejected = [
            RejectedRecord(
                source_system=source_system,
                reason=", ".join(
                    issues_by_row.get(index, [])
                ),
                payload=row_to_json(row),
            )
            for index, row in validation.invalid_data.iterrows()
        ]

        if rejected:
            repository = RejectedRecordRepository(context.session)
            repository.save_many(rejected)
            
    def _save_pipeline_run(
        self,
        context: PipelineContext,
        source: Path,
        source_system: str,
        status: str,
        error_message: str | None = None,
    ):
        repository = ETLRunRepository(context.session)

        run = context.tracker.build(
            source_system=source_system,
            source_file=str(source),
            extracted=context.extracted_records,
            loaded=context.loaded_records,
            duration=context.timer.total_time,
            status=status,
            error_message=error_message,
        )

        repository.save(run)

    def run(self, source: Path, source_system: str):
        logger.info("=" * 60)
        logger.info("Starting ETL Pipeline")
        
        with SessionLocal() as session:
            context = PipelineContext(session=session)
        
            try:
                dataframe = context.timer.measure(
                    "Extraction",
                    lambda: self._extract(source),
                )
                context.extracted_records = len(dataframe)
                
                context.timer.measure(
                    "Profiling",
                    lambda: self._profile(dataframe),
                )
                
                dataframe = context.timer.measure(
                    "Transformation",
                    lambda: self._transform(
                        dataframe,
                        source_system,
                    ),
                )
                
                validation = context.timer.measure(
                    "Validation",
                    lambda: self._validate(dataframe),
                )
                
                self._save_rejected_records(
                    validation,
                    source_system,
                    context,
                )
                
                context.timer.measure(
                    "Loading",
                    lambda: self._load(
                        validation.valid_data,
                        context,
                    ),
                )
                
                context.loaded_records = len(validation.valid_data)
                
                self._save_pipeline_run(
                    context=context,
                    source=source,
                    source_system=source_system,
                    status="SUCCESS",
                )
                
                context.session.commit()
                
                logger.info(
                    "Pipeline completed successfully. Loaded %s records.",
                    context.loaded_records,
                )
                
                logger.info("\n%s", context.timer.summary())
                
                return validation.valid_data
            except Exception as error:
                context.session.rollback()
                logger.exception("Pipeline execution failed")

                self._save_pipeline_run(
                    context=context,
                    source=source,
                    source_system=source_system,
                    status="FAILED",
                    error_message=str(error),
                )

                raise

    