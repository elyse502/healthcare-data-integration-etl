import pandas as pd


class DataValidator:
    """Runs business validation rules."""

    def validate(self, dataframe: pd.DataFrame) -> dict:
        return {
            "missing_patient_ids": int(
                dataframe["patient_id"].isna().sum()
            ),
            "invalid_genders": int(
                (~dataframe["gender"].isin(["Male", "Female"])).sum()
            ),
            "invalid_dates": int(
                dataframe["date_of_birth"].isna().sum()
            ),
        }