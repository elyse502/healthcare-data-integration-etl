import pandas as pd

from src.validate.rules.base import ValidationRule


class GenderRule(ValidationRule):
    @property
    def name(self):
        return "Invalid gender"

    def check(self, dataframe: pd.DataFrame):
        return ~dataframe["gender"].isin(
            [
                "Male",
                "Female",
            ]
        )