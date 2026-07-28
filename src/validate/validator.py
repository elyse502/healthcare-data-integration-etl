import pandas as pd
from src.validate.rules.gender import GenderRule
from src.validate.rules.patient_id import PatientIdRule
from src.validate.rules.date_of_birth import DateOfBirthRule
from src.validate.result import ValidationResult


class DataValidator:
    """Runs business validation rules."""
    def __init__(self):
        self.rules = [
            PatientIdRule(),
            GenderRule(),
            DateOfBirthRule(),
        ]

    def validate(self, dataframe: pd.DataFrame) -> dict:
        valid_mask = (
            dataframe["patient_id"].notna()
            & dataframe["gender"].isin(["Male", "Female"])
            & dataframe["date_of_birth"].notna()
        )
        
        valid_data = dataframe[valid_mask].copy()
        invalid_data = dataframe[~valid_mask].copy()
        
        report = {
            "missing_patient_ids": dataframe["patient_id"].isna().sum(),
            "invalid_genders": (~dataframe["gender"].isin(["Male", "Female"])).sum(),
            "invalid_dates": dataframe["date_of_birth"].isna().sum(),
        }
        
        return ValidationResult(
            valid_data=valid_data,
            invalid_data=invalid_data,
            report=report,
        )