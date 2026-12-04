import pytest

from src.extract.csv_extractor import CSVExtractor
from src.extract.excel_extractor import ExcelExtractor
from src.extract.factory import ExtractorFactory
from src.extract.json_extractor import JSONExtractor


def test_create_csv_extractor():
    extractor = ExtractorFactory.create("csv")

    assert isinstance(extractor, CSVExtractor)


def test_create_excel_extractor():
    extractor = ExtractorFactory.create("xlsx")

    assert isinstance(extractor, ExcelExtractor)


def test_create_json_extractor():
    extractor = ExtractorFactory.create("json")

    assert isinstance(extractor, JSONExtractor)


def test_source_type_is_case_insensitive():
    extractor = ExtractorFactory.create("CSV")

    assert isinstance(extractor, CSVExtractor)


def test_reject_unsupported_source_type():
    with pytest.raises(
        ValueError,
        match="Unsupported source type",
    ):
        ExtractorFactory.create("xml")


def test_reject_non_string_source_type():
    with pytest.raises(
        ValueError,
        match="must be a string",
    ):
        ExtractorFactory.create(None)
