import pandas as pd

from src.transform.cleaners import DataCleaner


def test_gender_standardization():
    dataframe = pd.DataFrame(
        {
            "gender": [
                "F",
                "Female",
                "female",
                "MALE",
                "m",
            ]
        }
    )

    cleaner = DataCleaner()

    result = cleaner.clean_gender(dataframe)

    assert result["gender"].tolist() == [
        "Female",
        "Female",
        "Female",
        "Male",
        "Male",
    ]
    
def test_date_conversion():
    dataframe = pd.DataFrame(
        {
            "date_of_birth": [
                "1999-01-15",
                "15/01/1999",
                "invalid",
            ]
        }
    )

    cleaner = DataCleaner()

    result = cleaner.clean_date_of_birth(dataframe)

    assert result["date_of_birth"].isna().sum() == 1