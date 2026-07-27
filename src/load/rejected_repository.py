from sqlalchemy.orm import Session
from src.database.models import RejectedRecord


class RejectedRecordRepository:

    def __init__(self, session: Session):
        self.session = session

    def save_many(self, records: list[RejectedRecord]):
        self.session.add_all(records)