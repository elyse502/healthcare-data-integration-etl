import pandas as pd
from src.validate.rules.base import ValidationRule


class DuplicatePatientIdRule(ValidationRule):
    """Detect duplicate patient IDs within the incoming dataset."""
    @property
    def name(self) -> str:
        return "Duplicate patient ID"

    def check(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.Series:
        return dataframe["patient_id"].duplicated(
            keep=False,
        )