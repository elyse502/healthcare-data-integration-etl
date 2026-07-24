import pandas as pd

from src.transform.standardizer import DataStandardizer


def test_standardize_hospital_a_columns():
    dataframe = pd.DataFrame(
        {
            "Patient ID": ["P001"],
            "Name": ["Alice"],
            "Gender": ["F"],
            "DOB": ["1999-01-15"],
            "Phone": ["0788123456"],
            "District": ["Gasabo"],
        }
    )

    standardizer = DataStandardizer()

    result = standardizer.standardize(
        dataframe,
        "hospital_a",
    )

    assert list(result.columns) == [
        "patient_id",
        "full_name",
        "gender",
        "date_of_birth",
        "phone_number",
        "district",
    ]