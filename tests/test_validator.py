import pandas as pd
from src.validate.validator import DataValidator


def build_issue_lookup(issues):
    lookup = {}

    for issue in issues:
        lookup.setdefault(
            issue.row_index,
            [],
        ).append(issue.message)

    return lookup

def test_validation_counts():
    dataframe = pd.DataFrame(
        {
            "patient_id": [
                "P001",
                None,
                "P003",
                "P004",
                "P001",
            ],
            "gender": [
                "Male",
                "Male",
                "Unknown",
                "Female",
                "Female",
            ],
            "date_of_birth": [
                "1999-01-15",
                "2000-01-01",
                "1998-05-10",
                None,
                "1995-06-01",
            ],
            "phone_number": [
                "0788123456",
                "0788123456",
                "0788123456",
                "0788123456",
                "12345",
            ],
        }
    )

    dataframe["date_of_birth"] = pd.to_datetime(
        dataframe["date_of_birth"],
        errors="coerce",
    )

    validator = DataValidator()

    result = validator.validate(dataframe)

    issues_by_row = build_issue_lookup(result.issues)

    assert result.report["Missing patient ID"] == 1
    assert result.report["Invalid gender"] == 1
    assert result.report["Invalid date of birth"] == 1
    assert result.report["Invalid phone number"] == 1
    assert result.report["Duplicate patient ID"] == 2

    assert len(result.valid_data) == 0
    assert len(result.invalid_data) == 5

    assert issues_by_row[0] == ["Duplicate patient ID"]
    assert issues_by_row[1] == ["Missing patient ID"]
    assert issues_by_row[2] == ["Invalid gender"]
    assert issues_by_row[3] == ["Invalid date of birth"]
    assert issues_by_row[4] == [
        "Duplicate patient ID",
        "Invalid phone number",
    ]

    assert set(result.invalid_data["patient_id"].fillna("MISSING")) == {
        "P001",
        "P003",
        "P004",
        "MISSING",
    }