import pandas as pd
from src.validate.result import ValidationResult


class DataValidator:
    """Runs business validation rules."""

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