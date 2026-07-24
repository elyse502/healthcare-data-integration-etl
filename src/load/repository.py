from sqlalchemy.orm import Session

from src.database.models import Patient


class PatientRepository:
    """Handles database operations for patients."""

    def __init__(self, session: Session):
        self.session = session

    def save_all(self, patients: list[Patient]) -> None:
        self.session.add_all(patients)