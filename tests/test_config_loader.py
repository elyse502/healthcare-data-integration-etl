from pathlib import Path

import pytest

from src.config.loader import SourceConfigLoader


def test_load_hospital_source():
    loader = SourceConfigLoader(Path("config/sources.yaml"))

    source = loader.get_source("hospital_a")

    assert source["type"] == "csv"
    assert source["path"] == "data/raw/hospital_a/patients.csv"


def test_load_all_configured_sources():
    loader = SourceConfigLoader(Path("config/sources.yaml"))

    config = loader.load()

    assert set(config["sources"]) == {
        "hospital_a",
        "hospital_b",
        "hospital_c",
    }


def test_reject_unknown_source():
    loader = SourceConfigLoader(Path("config/sources.yaml"))

    with pytest.raises(ValueError, match="Unknown source system"):
        loader.get_source("hospital_d")


def test_reject_unsupported_source_type(tmp_path):
    config_file = tmp_path / "sources.yaml"

    config_file.write_text(
        """
sources:
  hospital_a:
    type: xml
    path: patients.xml
""",
        encoding="utf-8",
    )

    loader = SourceConfigLoader(config_file)

    with pytest.raises(ValueError, match="Unsupported source type"):
        loader.load()


def test_reject_mismatched_file_extension(tmp_path):
    config_file = tmp_path / "sources.yaml"

    config_file.write_text(
        """
sources:
  hospital_a:
    type: csv
    path: patients.json
""",
        encoding="utf-8",
    )

    loader = SourceConfigLoader(config_file)

    with pytest.raises(ValueError, match="does not match"):
        loader.load()


def test_reject_missing_source_path(tmp_path):
    config_file = tmp_path / "sources.yaml"

    config_file.write_text(
        """
sources:
  hospital_a:
    type: csv
""",
        encoding="utf-8",
    )

    loader = SourceConfigLoader(config_file)

    with pytest.raises(ValueError, match="Missing or invalid path"):
        loader.load()
