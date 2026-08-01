import pandas as pd
from src.validate.rules.gender import GenderRule
from src.validate.rules.patient_id import PatientIdRule
from src.validate.rules.date_of_birth import DateOfBirthRule
from src.validate.rules.phone import PhoneNumberRule
from src.validate.rules.duplicate_patient import DuplicatePatientIdRule
from src.validate.result import ValidationResult


class DataValidator:
    """Runs business validation rules."""
    def __init__(self):
        self.rules = [
            PatientIdRule(),
            DuplicatePatientIdRule(),
            GenderRule(),
            DateOfBirthRule(),
            PhoneNumberRule(),
        ]

    def validate(self, dataframe):
        """
        Execute every validation rule.
        """
        report = {}
        issues = []

        invalid_mask = None

        for rule in self.rules:
            mask = rule.check(dataframe)
            failed_indexes = dataframe.index[mask]

            for index in failed_indexes:
                issues.append(
                    rule.build_issue(index)
                )
                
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
            issues=issues,
        )