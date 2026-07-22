from pathlib import Path

from src.extract.csv_extractor import CSVExtractor
from src.extract.excel_extractor import ExcelExtractor
from src.extract.json_extractor import JSONExtractor


class ExtractorFactory:
    """Creates extractors based on file type."""

    @staticmethod
    def create(source: Path):
        suffix = source.suffix.lower()

        if suffix == ".csv":
            return CSVExtractor()

        if suffix in {".xlsx", ".xls"}:
            return ExcelExtractor()

        if suffix == ".json":
            return JSONExtractor()

        raise ValueError(f"Unsupported file type: {suffix}")