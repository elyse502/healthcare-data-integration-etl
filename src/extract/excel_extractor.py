from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor
from src.extract.schemas import EXCEL_DTYPES


class ExcelExtractor(BaseExtractor):
    """Extract data from Excel files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_excel(
            source,
            dtype=EXCEL_DTYPES,
        )