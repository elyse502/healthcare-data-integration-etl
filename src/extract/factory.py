from src.extract.csv_extractor import CSVExtractor
from src.extract.excel_extractor import ExcelExtractor
from src.extract.json_extractor import JSONExtractor


class ExtractorFactory:
    """Creates extractors based on configured source type."""

    EXTRACTORS = {
        "csv": CSVExtractor,
        "xlsx": ExcelExtractor,
        "json": JSONExtractor,
    }

    @classmethod
    def create(cls, source_type: str):
        """Return the extractor associated with a source type."""

        if not isinstance(source_type, str):
            raise ValueError("Source type must be a string.")

        source_type = source_type.lower().strip()

        extractor_class = cls.EXTRACTORS.get(source_type)

        if extractor_class is None:
            raise ValueError(f"Unsupported source type: {source_type}")

        return extractor_class()
