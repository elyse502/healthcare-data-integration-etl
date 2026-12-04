from unittest.mock import MagicMock

import pandas as pd

from src.extract.factory import ExtractorFactory
from src.pipeline.etl_pipeline import ETLPipeline


def test_extract_uses_configured_source_type(tmp_path, monkeypatch):
    source = tmp_path / "patients.csv"
    source.touch()

    expected_dataframe = pd.DataFrame({"patient_id": ["001", "002"]})

    mock_extractor = MagicMock()
    mock_extractor.extract.return_value = expected_dataframe

    factory_mock = MagicMock(return_value=mock_extractor)

    monkeypatch.setattr(
        ExtractorFactory,
        "create",
        factory_mock,
    )

    pipeline = ETLPipeline()

    result = pipeline._extract(
        source=source,
        source_type="csv",
    )

    factory_mock.assert_called_once_with("csv")
    mock_extractor.extract.assert_called_once_with(source)

    pd.testing.assert_frame_equal(
        result,
        expected_dataframe,
    )
