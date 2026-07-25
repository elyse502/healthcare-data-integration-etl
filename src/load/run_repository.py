from sqlalchemy.orm import Session
from src.database.models import ETLRun


class ETLRunRepository:
    """Persists ETL execution history."""

    def __init__(self, session: Session):
        self.session = session

    def save(self, run: ETLRun) -> None:
        self.session.add(run)
        self.session.commit()