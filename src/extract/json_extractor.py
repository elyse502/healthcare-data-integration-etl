from pathlib import Path
import json

import pandas as pd

from src.extract.base import BaseExtractor


class JSONExtractor(BaseExtractor):
    """Extract data from JSON files."""

    def extract(self, source: Path) -> pd.DataFrame:
        with open(source, "r", encoding="utf-8") as file:
            data = json.load(file)

        dataframe = pd.DataFrame(data)

        # Preserve identifier columns as strings
        dataframe["patient_id"] = dataframe["patient_id"].astype("string")
        dataframe["phone"] = dataframe["phone"].astype("string")

        return dataframe