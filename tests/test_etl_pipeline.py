from pathlib import Path
from unittest.mock import MagicMock

import pandas as pd
import pytest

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


def test_failed_pipeline_persists_failure_record(monkeypatch):
    primary_session = MagicMock()
    audit_session = MagicMock()

    primary_context = MagicMock()
    primary_context.__enter__.return_value = primary_session

    audit_context = MagicMock()
    audit_context.__enter__.return_value = audit_session

    session_factory = MagicMock(side_effect=[primary_context, audit_context])

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        session_factory,
    )

    pipeline = ETLPipeline()

    pipeline._extract = MagicMock(side_effect=RuntimeError("Extraction failed"))

    save_run = MagicMock()

    monkeypatch.setattr(
        pipeline,
        "_save_pipeline_run",
        save_run,
    )

    with pytest.raises(RuntimeError, match="Extraction failed"):
        pipeline.run(
            source=Path("patients.csv"),
            source_system="hospital_a",
            source_type="csv",
        )

    primary_session.rollback.assert_called_once()
    audit_session.commit.assert_called_once()

    assert save_run.call_count == 1

    saved_arguments = save_run.call_args.kwargs

    assert saved_arguments["status"] == "FAILED"
    assert saved_arguments["error_message"] == "Extraction failed"
    assert saved_arguments["session"] is audit_session


def test_original_error_survives_failure_record_error(monkeypatch):
    primary_session = MagicMock()
    audit_session = MagicMock()

    primary_context = MagicMock()
    primary_context.__enter__.return_value = primary_session

    audit_context = MagicMock()
    audit_context.__enter__.return_value = audit_session

    session_factory = MagicMock(side_effect=[primary_context, audit_context])

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        session_factory,
    )

    pipeline = ETLPipeline()

    pipeline._extract = MagicMock(side_effect=RuntimeError("Original extraction error"))

    monkeypatch.setattr(
        pipeline,
        "_save_pipeline_run",
        MagicMock(side_effect=RuntimeError("Audit persistence error")),
    )

    with pytest.raises(
        RuntimeError,
        match="Original extraction error",
    ):
        pipeline.run(
            source=Path("patients.csv"),
            source_system="hospital_a",
            source_type="csv",
        )

    primary_session.rollback.assert_called_once()
    audit_session.commit.assert_not_called()
