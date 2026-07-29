import pandas as pd
from src.validate.validator import DataValidator


def test_validation_counts():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", None],
            "gender": ["Male", "Unknown"],
            "date_of_birth": [
                "1999-01-15",
                None,
            ],
        }
    )

    dataframe["date_of_birth"] = pd.to_datetime(
        dataframe["date_of_birth"],
        errors="coerce",
    )

    validator = DataValidator()

    result = validator.validate(dataframe)

    assert result.report["Missing patient ID"] == 1
    assert result.report["Invalid gender"] == 1
    assert result.report["Invalid date of birth"] == 1
    assert len(result.valid_data) == 1
    assert len(result.invalid_data) == 1