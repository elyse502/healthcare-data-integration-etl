from sqlalchemy.dialects.postgresql import insert

from src.database.models import Patient


class PatientRepository:
    def __init__(self, session):
        self.session = session

    def save_all(self, patients):
        values = [
            {
                "patient_id": patient.patient_id,
                "full_name": patient.full_name,
                "gender": patient.gender,
                "date_of_birth": patient.date_of_birth,
                "phone_number": patient.phone_number,
                "district": patient.district,
            }
            for patient in patients
        ]

        statement = insert(Patient).values(values)

        statement = statement.on_conflict_do_update(
            index_elements=["patient_id"],
            set_={
                "full_name": statement.excluded.full_name,
                "gender": statement.excluded.gender,
                "date_of_birth": statement.excluded.date_of_birth,
                "phone_number": statement.excluded.phone_number,
                "district": statement.excluded.district,
            },
        )

        self.session.execute(statement)