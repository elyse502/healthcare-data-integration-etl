import json

from src.extract.json_extractor import JSONExtractor


def test_extract_json_records(tmp_path):
    source = tmp_path / "patients.json"

    records = [
        {
            "patient_id": "00125",
            "patient_name": "Alice",
            "phone": "0788123456",
        }
    ]

    source.write_text(
        json.dumps(records),
        encoding="utf-8",
    )

    extractor = JSONExtractor()
    dataframe = extractor.extract(source)

    assert len(dataframe) == 1
    assert dataframe.loc[0, "patient_id"] == "00125"
    assert dataframe.loc[0, "phone"] == "0788123456"


def test_extract_json_without_patient_specific_columns(tmp_path):
    source = tmp_path / "facilities.json"

    records = [
        {
            "facility_name": "Hospital A",
            "district": "Gasabo",
        }
    ]

    source.write_text(
        json.dumps(records),
        encoding="utf-8",
    )

    extractor = JSONExtractor()
    dataframe = extractor.extract(source)

    assert len(dataframe) == 1
    assert "facility_name" in dataframe.columns
    assert "district" in dataframe.columns


def test_reject_invalid_json_structure(tmp_path):
    source = tmp_path / "patients.json"

    source.write_text(
        json.dumps("invalid records"),
        encoding="utf-8",
    )

    extractor = JSONExtractor()

    import pytest

    with pytest.raises(ValueError, match="list or dictionary"):
        extractor.extract(source)
