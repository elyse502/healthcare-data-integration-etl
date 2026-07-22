from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class DatasetProfile:
    rows: int
    columns: int
    column_names: list[str]
    data_types: dict[str, str]
    missing_values: dict[str, int]
    duplicate_rows: int


class DataProfiler:
    """Profiles pandas DataFrames."""

    def profile(self, dataframe: pd.DataFrame) -> DatasetProfile:
        return DatasetProfile(
            rows=len(dataframe),
            columns=len(dataframe.columns),
            column_names=list(dataframe.columns),
            data_types={
                column: str(dtype)
                for column, dtype in dataframe.dtypes.items()
            },
            missing_values=dataframe.isnull().sum().to_dict(),
            duplicate_rows=int(dataframe.duplicated().sum()),
        )