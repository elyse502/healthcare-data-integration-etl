from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor
from src.extract.schemas import CSV_DTYPES


class CSVExtractor(BaseExtractor):
    """Extract data from CSV files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_csv(
            source,
            dtype=CSV_DTYPES,
        )