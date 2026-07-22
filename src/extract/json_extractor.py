from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor


class JSONExtractor(BaseExtractor):
    """Extract data from JSON files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_json(source)