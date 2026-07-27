from dataclasses import dataclass

import pandas as pd


@dataclass
class ValidationResult:
    """Represents the outcome of data validation."""
    valid_data: pd.DataFrame

    invalid_data: pd.DataFrame

    report: dict[str, int]