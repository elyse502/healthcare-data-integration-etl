import json
from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor


class JSONExtractor(BaseExtractor):
    """Extract data from JSON files."""

    def extract(self, source: Path) -> pd.DataFrame:
        with Path(source).open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, (list, dict)):
            raise ValueError("JSON source must contain a list or dictionary.")

        return pd.DataFrame(data)
