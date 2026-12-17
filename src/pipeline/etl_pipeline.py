from pathlib import Path

from sqlalchemy.exc import DBAPIError
from sqlalchemy.orm import Session

from src.database.connection import SessionLocal
from src.database.models import ETLRun, RejectedRecord
from src.database.retry import (
    CommitOutcomeUnknownError,
    execute_with_retry,
    is_commit_outcome_unknown,
)
from src.extract.factory import ExtractorFactory
from src.load.loader import DataLoader
from src.load.rejected_repository import RejectedRecordRepository
from src.load.run_repository import ETLRunRepository
from src.logging.logger import logger
from src.pipeline.context import PipelineContext
from src.profiling.profiler import DataProfiler
from src.profiling.report import DataQualityReport
from src.transform.cleaners import DataCleaner
from src.transform.standardizer import DataStandardizer
from src.utils.json import row_to_json
from src.validate.report import ValidationReport
from src.validate.validator import DataValidator


class ETLPipeline:
    """Coordinates the ETL workflow."""

    def __init__(self):
        self.profiler = DataProfiler()
        self.standardizer = DataStandardizer()
        self.cleaner = DataCleaner()
        self.validator = DataValidator()

    def _extract(self, source: Path, source_type: str):
        """Extract data using the configured source type."""
        logger.info(
            "Starting extraction for source type: %s",
            source_type,
        )

        extractor = ExtractorFactory.create(source_type)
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
        etl_run_id: int,
        context: PipelineContext,
    ) -> None:
        """Persist invalid records linked to their ETL execution."""

        issues_by_row = {}

        for issue in validation.issues:
            issues_by_row.setdefault(
                issue.row_index,
                [],
            ).append(issue.message)

        rejected = [
            RejectedRecord(
                source_system=source_system,
                reason=", ".join(issues_by_row.get(index, [])),
                payload=row_to_json(row),
                etl_run_id=etl_run_id,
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
        session: Session | None = None,
    ) -> ETLRun:
        """Build and stage an ETL execution record."""

        active_session = session if session is not None else context.session

        repository = ETLRunRepository(active_session)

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

        return run

    def _persist(
        self,
        validation,
        source: Path,
        source_system: str,
        context: PipelineContext,
    ) -> None:
        """Persist one ETL execution in a single database transaction."""

        if context.session is None:
            raise RuntimeError("A database session is required for persistence.")

        run = self._save_pipeline_run(
            context=context,
            source=source,
            source_system=source_system,
            status="SUCCESS",
        )

        context.session.flush()

        self._save_rejected_records(
            validation=validation,
            source_system=source_system,
            etl_run_id=run.id,
            context=context,
        )

        context.timer.measure(
            "Loading",
            lambda: self._load(
                validation.valid_data,
                context,
            ),
        )

        context.loaded_records = len(validation.valid_data)

        context.tracker.complete(
            run=run,
            loaded=context.loaded_records,
            duration=context.timer.total_time,
        )

        try:
            context.session.commit()
        except DBAPIError as error:
            if is_commit_outcome_unknown(error):
                raise CommitOutcomeUnknownError(
                    "The database connection failed during commit. "
                    "The transaction outcome is unknown. "
                    "Automatic retry has been stopped."
                ) from error

            raise

    def _persist_attempt(
        self,
        validation,
        source: Path,
        source_system: str,
        context: PipelineContext,
    ) -> None:
        """Execute persistence using a fresh database session."""

        with SessionLocal() as session:
            attempt_context = PipelineContext(
                session=session,
                timer=context.timer,
                tracker=context.tracker,
                extracted_records=context.extracted_records,
            )

            try:
                self._persist(
                    validation=validation,
                    source=source,
                    source_system=source_system,
                    context=attempt_context,
                )

            except Exception:
                try:
                    session.rollback()
                except Exception:
                    logger.exception(
                        "Database rollback failed after persistence error."
                    )

                raise

            context.loaded_records = attempt_context.loaded_records

    def run(
        self,
        source: Path,
        source_system: str,
        source_type: str,
    ):
        logger.info("=" * 60)
        logger.info("Starting ETL Pipeline")

        context = PipelineContext()

        try:
            dataframe = context.timer.measure(
                "Extraction",
                lambda: self._extract(
                    source,
                    source_type,
                ),
            )
            context.extracted_records = len(dataframe)

            profile = context.timer.measure(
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

            DataQualityReport.log(
                source_system=source_system,
                profile=profile,
                validation=validation,
            )

            execute_with_retry(
                lambda: self._persist_attempt(
                    validation=validation,
                    source=source,
                    source_system=source_system,
                    context=context,
                )
            )

            logger.info(
                "Pipeline completed successfully. Loaded %s records.",
                context.loaded_records,
            )

            logger.info("\n%s", context.timer.summary())

            return validation.valid_data

        except Exception as error:
            if isinstance(error, CommitOutcomeUnknownError):
                logger.critical(
                    "ETL persistence outcome is unknown for source %s. "
                    "Skipping failure audit to avoid recording a potentially "
                    "successful transaction as failed.",
                    source_system,
                    exc_info=True,
                )
                logger.info("\n%s", context.timer.summary())
                raise

            logger.exception("Pipeline execution failed")
            logger.info("\n%s", context.timer.summary())

            try:
                with SessionLocal() as audit_session:
                    self._save_pipeline_run(
                        context=context,
                        source=source,
                        source_system=source_system,
                        status="FAILED",
                        error_message=str(error),
                        session=audit_session,
                    )

                    audit_session.commit()

                    logger.info(
                        "Failed ETL run recorded for source: %s",
                        source_system,
                    )

            except Exception:
                logger.exception(
                    "Failed to persist the ETL failure record for source: %s",
                    source_system,
                )

            raise
