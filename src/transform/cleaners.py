import pandas as pd


class DataCleaner:
    """Applies business cleaning rules."""

    GENDER_MAPPING = {
        "F": "Female",
        "Female": "Female",
        "female": "Female",
        "FEMALE": "Female",
        "f": "Female",

        "M": "Male",
        "Male": "Male",
        "male": "Male",
        "MALE": "Male",
        "m": "Male",
    }

    def clean_gender(self, dataframe: pd.DataFrame) -> pd.DataFrame:
        dataframe = dataframe.copy()

        dataframe["gender"] = (
            dataframe["gender"]
            .astype(str)
            .str.strip()
            .map(self.GENDER_MAPPING)
        )

        return dataframe
    
    def clean_date_of_birth(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        dataframe = dataframe.copy()

        dataframe["date_of_birth"] = pd.to_datetime(
            dataframe["date_of_birth"],
            format="mixed",
            errors="coerce",
            dayfirst=True,
        )

        return dataframe