import pandas as pd

from src.validate.rules.base import ValidationRule


class DateOfBirthRule(ValidationRule):
    @property
    def name(self):
        return "Invalid date of birth"

    def check(self, dataframe):
        return dataframe["date_of_birth"].isna()