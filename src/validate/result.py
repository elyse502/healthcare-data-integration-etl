from dataclasses import dataclass
import pandas as pd


@dataclass
class ValidationResult:
    valid_data: pd.DataFrame
    invalid_data: pd.DataFrame
    report: dict

    invalid_reasons: dict[int, list[str]]