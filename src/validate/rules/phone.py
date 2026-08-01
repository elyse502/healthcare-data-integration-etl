import pandas as pd
from src.validate.rules.base import ValidationRule


class PhoneNumberRule(ValidationRule):
    """Validates Rwanda phone numbers."""
    @property
    def name(self) -> str:
        return "Invalid phone number"

    def check(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.Series:
        phone = dataframe["phone_number"].fillna("")

        return ~phone.str.fullmatch(
            r"(07\d{8}|2507\d{8})"
        )