import pandas as pd
from src.validate.validator import DataValidator


def test_validation_counts():
    dataframe = pd.DataFrame(
        {
            "patient_id": [
                "P001",
                None,
                "P003",
                "P004",
            ],
            "gender": [
                "Male",
                "Male",
                "Unknown",
                "Female",
            ],
            "date_of_birth": [
                "1999-01-15",
                "2000-01-01",
                "1998-05-10",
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
    assert len(result.invalid_data) == 3

    assert result.invalid_reasons[1] == [
        "Missing patient ID",
    ]

    assert result.invalid_reasons[2] == [
        "Invalid gender",
    ]

    assert result.invalid_reasons[3] == [
        "Invalid date of birth",
    ]
    
    assert result.valid_data.iloc[0]["patient_id"] == "P001"

    assert set(result.invalid_data["patient_id"].fillna("MISSING")) == {
        "MISSING",
        "P003",
        "P004",
    }