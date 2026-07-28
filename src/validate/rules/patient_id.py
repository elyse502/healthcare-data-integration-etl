import pandas as pd

from src.validate.rules.base import ValidationRule


class PatientIdRule(ValidationRule):
    @property
    def name(self):
        return "Missing patient ID"

    def check(self, dataframe):
        return dataframe["patient_id"].isna()