import pandas as pd
from src.validate.rules.gender import GenderRule
from src.validate.rules.patient_id import PatientIdRule
from src.validate.rules.date_of_birth import DateOfBirthRule
from src.validate.rules.phone import PhoneNumberRule
from src.validate.result import ValidationResult


class DataValidator:
    """Runs business validation rules."""
    def __init__(self):
        self.rules = [
            PatientIdRule(),
            GenderRule(),
            DateOfBirthRule(),
            PhoneNumberRule(),
        ]

    def validate(self, dataframe):
        """
        Execute every validation rule.
        """
        report = {}
        invalid_reasons = {}

        invalid_mask = None

        for rule in self.rules:
            mask = rule.check(dataframe)
            failed_indexes = dataframe.index[mask]

            for index in failed_indexes:
                invalid_reasons.setdefault(index, []).append(rule.name)
                
            report[rule.name] = int(mask.sum())

            if invalid_mask is None:
                invalid_mask = mask
            else:
                invalid_mask |= mask

        valid_data = dataframe.loc[~invalid_mask].copy()

        invalid_data = dataframe.loc[invalid_mask].copy()

        return ValidationResult(
            valid_data=valid_data,
            invalid_data=invalid_data,
            report=report,
            invalid_reasons=invalid_reasons,
        )