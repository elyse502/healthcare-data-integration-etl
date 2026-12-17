from dataclasses import dataclass
from pathlib import Path

from src.config.loader import SourceConfigLoader
from src.logging.logger import logger
from src.pipeline.etl_pipeline import ETLPipeline


@dataclass
class SourceRunResult:
    """Stores the execution outcome of one configured source."""

    source_system: str
    source_file: str
    status: str
    loaded_records: int = 0
    error_message: str | None = None


class ETLOrchestrator:
    """Coordinates ETL execution across configured sources."""

    def __init__(
        self,
        config_path: Path,
        pipeline: ETLPipeline | None = None,
    ):
        self.config_path = Path(config_path)
        self.config_loader = SourceConfigLoader(self.config_path)
        self.pipeline = pipeline if pipeline is not None else ETLPipeline()

        # The configuration lives in the project's config directory.
        self.project_root = self.config_path.resolve().parent.parent

    def _resolve_source_path(self, configured_path: str) -> Path:
        """Resolve a configured source path against the project root."""

        source_path = Path(configured_path)

        if not source_path.is_absolute():
            source_path = self.project_root / source_path

        return source_path

    def run_all(self) -> list[SourceRunResult]:
        """Execute the ETL pipeline for every configured source."""

        configuration = self.config_loader.load()
        results = []

        sources = configuration["sources"]

        logger.info(
            "Starting multi-source ETL orchestration for %s sources",
            len(sources),
        )

        for source_system, source_config in sources.items():
            source_path = self._resolve_source_path(source_config["path"])
            source_type = source_config["type"]

            logger.info(
                "Processing source: %s",
                source_system,
            )

            try:
                valid_data = self.pipeline.run(
                    source=source_path,
                    source_system=source_system,
                    source_type=source_type,
                )

                result = SourceRunResult(
                    source_system=source_system,
                    source_file=str(source_path),
                    status="SUCCESS",
                    loaded_records=len(valid_data),
                )

            except Exception as error:
                logger.exception(
                    "ETL execution failed for source: %s",
                    source_system,
                )

                result = SourceRunResult(
                    source_system=source_system,
                    source_file=str(source_path),
                    status="FAILED",
                    error_message=str(error),
                )

            results.append(result)

        successful_sources = sum(result.status == "SUCCESS" for result in results)

        failed_sources = sum(result.status == "FAILED" for result in results)

        total_loaded_records = sum(result.loaded_records for result in results)

        summary = "\n".join(
            [
                "=" * 60,
                "MULTI-SOURCE ETL EXECUTION SUMMARY",
                "=" * 60,
                f"{'Total sources':<20}: {len(results)}",
                f"{'Successful sources':<20}: {successful_sources}",
                f"{'Failed sources':<20}: {failed_sources}",
                f"{'Total loaded records':<20}: {total_loaded_records}",
                "=" * 60,
            ]
        )

        logger.info("\n%s", summary)

        return results
