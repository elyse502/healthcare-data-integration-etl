from src.database.models import Patient
from src.load.repository import PatientRepository


class DataLoader:
    """Loads validated data into PostgreSQL."""

    def __init__(self, session):
        self.repository = PatientRepository(session)

    def load(self, dataframe):
        try:
            patients = []

            for row in dataframe.itertuples(index=False):
                patients.append(
                    Patient(
                        patient_id=row.patient_id,
                        full_name=row.full_name,
                        gender=row.gender,
                        date_of_birth=row.date_of_birth.date(),
                        phone_number=row.phone_number,
                        district=row.district,
                    )
                )

            self.repository.save_all(patients)
            self.repository.session.commit()
        except Exception:
            self.repository.session.rollback()
            raise