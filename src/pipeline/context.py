from dataclasses import dataclass, field

from sqlalchemy.orm import Session

from src.monitoring.run_tracker import ETLRunTracker
from src.monitoring.timer import StageTimer


@dataclass
class PipelineContext:
    """Shared resources for one ETL execution."""

    session: Session | None = None

    timer: StageTimer = field(default_factory=StageTimer)

    tracker: ETLRunTracker = field(default_factory=ETLRunTracker)

    extracted_records: int = 0

    loaded_records: int = 0
