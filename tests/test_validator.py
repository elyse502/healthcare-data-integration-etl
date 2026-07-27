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

    assert result.report["missing_patient_ids"] == 1
    assert result.report["invalid_genders"] == 1
    assert result.report["invalid_dates"] == 1
    assert len(result.valid_data) == 1
    assert len(result.invalid_data) == 1