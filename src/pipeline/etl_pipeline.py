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

        return profile
    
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
        results = self.validator.validate(dataframe)
        ValidationReport.log(results)

        return results
    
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
                
                context.timer.measure(
                    "Validation",
                    lambda: self._validate(dataframe),
                )
                
                context.timer.measure(
                    "Loading",
                    lambda: self._load(
                        dataframe,
                        context,
                    )
                )
                context.loaded_records = len(dataframe)
                
                repository = ETLRunRepository(context.session)

                run = context.tracker.build(
                    source_system=source_system,
                    source_file=str(source),
                    extracted=context.extracted_records,
                    loaded=context.loaded_records,
                    duration=context.timer.total_time,
                    status="SUCCESS",
                )

                repository.save(run)
                
                logger.info(
                    "Pipeline completed successfully. Loaded %s records.",
                    len(dataframe),
                )
                
                logger.info("\n%s", context.timer.summary())
                
                return dataframe
            except Exception as error:
                logger.exception("Pipeline execution failed")

                repository = ETLRunRepository(context.session)

                run = context.tracker.build(
                    source_system=source_system,
                    source_file=str(source),
                    extracted=0,
                    loaded=0,
                    duration=context.timer.total_time,
                    status="FAILED",
                    error_message=str(error),
                )

                repository.save(run)

                raise

    