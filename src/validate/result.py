from dataclasses import dataclass
import pandas as pd
from src.validate.issue import ValidationIssue


@dataclass(slots=True)
class ValidationResult:
    valid_data: pd.DataFrame
    invalid_data: pd.DataFrame
    report: dict[str, int]
    issues: list[ValidationIssue]