import pandas as pd

from src.transform.mappings import COLUMN_MAPPINGS


class DataStandardizer:
    """Standardizes source datasets into a common schema."""

    def standardize(
        self,
        dataframe: pd.DataFrame,
        source_system: str,
    ) -> pd.DataFrame:

        mapping = COLUMN_MAPPINGS[source_system]

        dataframe = dataframe.rename(columns=mapping)

        return dataframe