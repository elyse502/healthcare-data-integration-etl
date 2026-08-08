from pathlib import Path
from src.config.loader import SourceConfigLoader


def test_load_hospital_source():
    loader = SourceConfigLoader(
        Path("config/sources.yaml")
    )

    source = loader.get_source("hospital_a")

    assert source["type"] == "csv"
    assert source["path"] == "data/raw/hospital_a/patients.csv"