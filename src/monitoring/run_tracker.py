from datetime import UTC, datetime

from src.database.models import ETLRun


class ETLRunTracker:
    """Builds ETL execution records."""

    def __init__(self):
        self.started_at = datetime.now(UTC)

    def build(
        self,
        source_system: str,
        source_file: str,
        extracted: int,
        loaded: int,
        duration: float,
        status: str,
        error_message: str | None = None,
    ) -> ETLRun:
        return ETLRun(
            source_system=source_system,
            source_file=source_file,
            status=status,
            extracted_records=extracted,
            loaded_records=loaded,
            duration_seconds=duration,
            started_at=self.started_at,
            completed_at=datetime.now(UTC),
            error_message=error_message,
        )
