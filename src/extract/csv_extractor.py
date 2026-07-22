from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor


class CSVExtractor(BaseExtractor):
    """Extract data from CSV files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_csv(source)