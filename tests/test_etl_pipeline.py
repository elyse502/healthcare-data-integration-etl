from pathlib import Path
from types import SimpleNamespace
from unittest.mock import ANY, MagicMock, call

import pandas as pd
import pytest
from sqlalchemy.exc import DBAPIError

from src.database.retry import CommitOutcomeUnknownError
from src.extract.factory import ExtractorFactory
from src.pipeline.etl_pipeline import ETLPipeline


def make_database_error(sqlstate="08006", connection_invalidated=False):
    original_error = Exception("Database operation failed")

    if sqlstate:
        original_error.pgcode = sqlstate

    return DBAPIError(
        statement="COMMIT",
        params={},
        orig=original_error,
        connection_invalidated=connection_invalidated,
    )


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
    audit_session = MagicMock()

    audit_context = MagicMock()
    audit_context.__enter__.return_value = audit_session

    session_factory = MagicMock(return_value=audit_context)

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

    session_factory.assert_called_once_with()
    audit_session.commit.assert_called_once()

    assert save_run.call_count == 1

    saved_arguments = save_run.call_args.kwargs

    assert saved_arguments["status"] == "FAILED"
    assert saved_arguments["error_message"] == "Extraction failed"
    assert saved_arguments["session"] is audit_session


def test_original_error_survives_failure_record_error(monkeypatch):
    audit_session = MagicMock()

    audit_context = MagicMock()
    audit_context.__enter__.return_value = audit_session

    session_factory = MagicMock(return_value=audit_context)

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

    session_factory.assert_called_once_with()
    audit_session.commit.assert_not_called()


def test_rejected_records_are_linked_to_etl_run(monkeypatch):
    pipeline = ETLPipeline()

    invalid_data = pd.DataFrame(
        {"patient_id": ["P001"]},
        index=[5],
    )

    validation = SimpleNamespace(
        invalid_data=invalid_data,
        issues=[
            SimpleNamespace(
                row_index=5,
                message="Invalid date of birth",
            ),
        ],
    )

    saved_records = {}

    class MockRejectedRecordRepository:
        def __init__(self, session):
            self.session = session

        def save_many(self, records):
            saved_records["records"] = records

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.RejectedRecordRepository",
        MockRejectedRecordRepository,
    )

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.row_to_json",
        lambda row: row.to_dict(),
    )

    pipeline._save_rejected_records(
        validation=validation,
        source_system="hospital_a",
        etl_run_id=42,
        context=SimpleNamespace(session=MagicMock()),
    )

    records = saved_records["records"]

    assert len(records) == 1
    assert records[0].etl_run_id == 42
    assert records[0].source_system == "hospital_a"
    assert records[0].reason == "Invalid date of birth"
    assert records[0].payload == {"patient_id": "P001"}


def test_pipeline_flushes_etl_run_before_saving_rejected_records(
    monkeypatch,
):
    primary_session = MagicMock()

    session_context = MagicMock()
    session_context.__enter__.return_value = primary_session

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        MagicMock(return_value=session_context),
    )

    pipeline = ETLPipeline()

    dataframe = pd.DataFrame(
        {"patient_id": ["P001"]},
    )

    validation = SimpleNamespace(
        valid_data=dataframe,
        invalid_data=pd.DataFrame(),
        report={},
        issues=[],
    )

    pipeline._extract = MagicMock(return_value=dataframe)
    pipeline._profile = MagicMock()
    pipeline._transform = MagicMock(return_value=dataframe)
    pipeline._validate = MagicMock(return_value=validation)
    pipeline._load = MagicMock()

    etl_run = MagicMock()
    etl_run.id = 73

    pipeline._save_pipeline_run = MagicMock(
        return_value=etl_run,
    )

    save_rejected = MagicMock()

    pipeline._save_rejected_records = save_rejected

    # Track the order of database flush and rejection persistence.
    operations = MagicMock()
    operations.attach_mock(primary_session.flush, "flush")
    operations.attach_mock(save_rejected, "save_rejected")

    pipeline.run(
        source=Path("patients.csv"),
        source_system="hospital_a",
        source_type="csv",
    )

    operations.assert_has_calls(
        [
            call.flush(),
            call.save_rejected(
                validation=validation,
                source_system="hospital_a",
                etl_run_id=73,
                context=ANY,
            ),
        ],
    )

    primary_session.commit.assert_called_once()


def test_pipeline_rolls_back_rejections_when_loading_fails(monkeypatch):
    primary_session = MagicMock()
    audit_session = MagicMock()

    primary_context = MagicMock()
    primary_context.__enter__.return_value = primary_session

    audit_context = MagicMock()
    audit_context.__enter__.return_value = audit_session

    session_factory = MagicMock(
        side_effect=[primary_context, audit_context],
    )

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        session_factory,
    )

    pipeline = ETLPipeline()

    dataframe = pd.DataFrame(
        {"patient_id": ["P001"]},
    )

    validation = SimpleNamespace(
        valid_data=dataframe,
        invalid_data=pd.DataFrame(),
        report={},
        issues=[],
    )

    pipeline._extract = MagicMock(return_value=dataframe)
    pipeline._profile = MagicMock()
    pipeline._transform = MagicMock(return_value=dataframe)
    pipeline._validate = MagicMock(return_value=validation)

    pipeline._load = MagicMock(
        side_effect=RuntimeError("Database loading failed"),
    )

    etl_run = MagicMock()
    etl_run.id = 73

    save_run = MagicMock(return_value=etl_run)
    save_rejected = MagicMock()

    pipeline._save_pipeline_run = save_run
    pipeline._save_rejected_records = save_rejected

    with pytest.raises(
        RuntimeError,
        match="Database loading failed",
    ):
        pipeline.run(
            source=Path("patients.csv"),
            source_system="hospital_a",
            source_type="csv",
        )

    primary_session.flush.assert_called_once()
    save_rejected.assert_called_once()

    primary_session.rollback.assert_called_once()
    primary_session.commit.assert_not_called()

    assert save_run.call_count == 2

    failure_audit_arguments = save_run.call_args.kwargs

    assert failure_audit_arguments["status"] == "FAILED"
    assert failure_audit_arguments["error_message"] == ("Database loading failed")
    assert failure_audit_arguments["session"] is audit_session

    audit_session.commit.assert_called_once()


def test_failed_pipeline_logs_execution_timing_summary(monkeypatch):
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

    timestamps = iter([10.0, 12.5])

    monkeypatch.setattr(
        "src.monitoring.timer.perf_counter",
        lambda: next(timestamps),
    )

    logger_mock = MagicMock()

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.logger",
        logger_mock,
    )

    pipeline = ETLPipeline()

    pipeline._extract = MagicMock(side_effect=RuntimeError("Extraction failed"))

    with pytest.raises(RuntimeError, match="Extraction failed"):
        pipeline.run(
            source=Path("patients.csv"),
            source_system="hospital_a",
            source_type="csv",
        )

    timing_calls = [
        call_args
        for call_args in logger_mock.info.call_args_list
        if call_args.args and call_args.args[0] == "\n%s"
    ]

    assert len(timing_calls) == 1
    assert "Extraction" in timing_calls[0].args[1]
    assert "2.500 s" in timing_calls[0].args[1]
    assert "Total" in timing_calls[0].args[1]


def test_pipeline_logs_data_quality_report(monkeypatch):
    primary_session = MagicMock()

    session_context = MagicMock()
    session_context.__enter__.return_value = primary_session

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        MagicMock(return_value=session_context),
    )

    pipeline = ETLPipeline()

    dataframe = pd.DataFrame(
        {"patient_id": ["P001"]},
    )

    profile = MagicMock()

    validation = SimpleNamespace(
        valid_data=dataframe,
        invalid_data=pd.DataFrame(),
        report={"missing_patient_id": 0},
        issues=[],
    )

    pipeline._extract = MagicMock(return_value=dataframe)
    pipeline._profile = MagicMock(return_value=profile)
    pipeline._transform = MagicMock(return_value=dataframe)
    pipeline._validate = MagicMock(return_value=validation)
    pipeline._load = MagicMock()

    etl_run = MagicMock()
    etl_run.id = 73

    pipeline._save_pipeline_run = MagicMock(return_value=etl_run)
    pipeline._save_rejected_records = MagicMock()

    report_mock = MagicMock()

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.DataQualityReport.log",
        report_mock,
    )

    pipeline.run(
        source=Path("patients.csv"),
        source_system="hospital_a",
        source_type="csv",
    )

    report_mock.assert_called_once_with(
        source_system="hospital_a",
        profile=profile,
        validation=validation,
    )


def test_uncertain_commit_stops_retry_and_skips_failure_audit(monkeypatch):
    primary_session = MagicMock()
    audit_session = MagicMock()

    primary_context = MagicMock()
    primary_context.__enter__.return_value = primary_session

    audit_context = MagicMock()
    audit_context.__enter__.return_value = audit_session

    session_factory = MagicMock(return_value=primary_context)

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        session_factory,
    )

    pipeline = ETLPipeline()

    dataframe = pd.DataFrame({"patient_id": ["P001"]})

    validation = SimpleNamespace(
        valid_data=dataframe,
        invalid_data=pd.DataFrame(),
        report={},
        issues=[],
    )

    pipeline._extract = MagicMock(return_value=dataframe)
    pipeline._profile = MagicMock()
    pipeline._transform = MagicMock(return_value=dataframe)
    pipeline._validate = MagicMock(return_value=validation)
    pipeline._load = MagicMock()

    etl_run = MagicMock()
    etl_run.id = 73

    pipeline._save_pipeline_run = MagicMock(return_value=etl_run)
    pipeline._save_rejected_records = MagicMock()

    primary_session.commit.side_effect = make_database_error(
        sqlstate="08006",
    )

    with pytest.raises(CommitOutcomeUnknownError):
        pipeline.run(
            source=Path("patients.csv"),
            source_system="hospital_a",
            source_type="csv",
        )

    session_factory.assert_called_once_with()
    primary_session.commit.assert_called_once()
    primary_session.rollback.assert_called_once()

    pipeline._extract.assert_called_once()
    pipeline._profile.assert_called_once()
    pipeline._transform.assert_called_once()
    pipeline._validate.assert_called_once()

    pipeline._save_pipeline_run.assert_called_once()

    audit_session.commit.assert_not_called()


def test_transient_commit_failure_retries_with_fresh_session(monkeypatch):
    first_session = MagicMock()
    second_session = MagicMock()

    first_context = MagicMock()
    first_context.__enter__.return_value = first_session

    second_context = MagicMock()
    second_context.__enter__.return_value = second_session

    session_factory = MagicMock(
        side_effect=[first_context, second_context],
    )

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        session_factory,
    )

    monkeypatch.setattr(
        "src.database.retry.time.sleep",
        MagicMock(),
    )

    pipeline = ETLPipeline()

    dataframe = pd.DataFrame({"patient_id": ["P001"]})

    validation = SimpleNamespace(
        valid_data=dataframe,
        invalid_data=pd.DataFrame(),
        report={},
        issues=[],
    )

    pipeline._extract = MagicMock(return_value=dataframe)
    pipeline._profile = MagicMock()
    pipeline._transform = MagicMock(return_value=dataframe)
    pipeline._validate = MagicMock(return_value=validation)
    pipeline._load = MagicMock()

    etl_run = MagicMock()
    etl_run.id = 73

    pipeline._save_pipeline_run = MagicMock(return_value=etl_run)
    pipeline._save_rejected_records = MagicMock()

    first_session.commit.side_effect = make_database_error(
        sqlstate="40001",
    )

    result = pipeline.run(
        source=Path("patients.csv"),
        source_system="hospital_a",
        source_type="csv",
    )

    session_factory.assert_has_calls(
        [
            call(),
            call(),
        ],
    )

    assert session_factory.call_count == 2

    first_session.rollback.assert_called_once()
    first_session.commit.assert_called_once()

    second_session.commit.assert_called_once()
    second_session.rollback.assert_not_called()

    assert pipeline._save_pipeline_run.call_count == 2
    assert pipeline._load.call_count == 2

    pipeline._extract.assert_called_once()
    pipeline._profile.assert_called_once()
    pipeline._transform.assert_called_once()
    pipeline._validate.assert_called_once()

    pd.testing.assert_frame_equal(result, dataframe)


def test_retry_exhaustion_persists_failure_record(monkeypatch):
    first_session = MagicMock()
    second_session = MagicMock()
    audit_session = MagicMock()

    contexts = []

    for session in (
        first_session,
        second_session,
        audit_session,
    ):
        context = MagicMock()
        context.__enter__.return_value = session
        contexts.append(context)

    session_factory = MagicMock(side_effect=contexts)

    monkeypatch.setattr(
        "src.pipeline.etl_pipeline.SessionLocal",
        session_factory,
    )

    monkeypatch.setattr(
        "src.database.retry.settings",
        SimpleNamespace(
            db_max_retries=1,
            db_retry_base_delay=0,
            db_retry_max_delay=0,
        ),
    )

    monkeypatch.setattr(
        "src.database.retry.time.sleep",
        MagicMock(),
    )

    pipeline = ETLPipeline()

    dataframe = pd.DataFrame({"patient_id": ["P001"]})

    validation = SimpleNamespace(
        valid_data=dataframe,
        invalid_data=pd.DataFrame(),
        report={},
        issues=[],
    )

    pipeline._extract = MagicMock(return_value=dataframe)
    pipeline._profile = MagicMock()
    pipeline._transform = MagicMock(return_value=dataframe)
    pipeline._validate = MagicMock(return_value=validation)
    pipeline._load = MagicMock()

    etl_run = MagicMock()
    etl_run.id = 74

    save_run = MagicMock(return_value=etl_run)
    pipeline._save_pipeline_run = save_run
    pipeline._save_rejected_records = MagicMock()

    transient_error = make_database_error(sqlstate="40001")

    first_session.commit.side_effect = transient_error
    second_session.commit.side_effect = transient_error

    with pytest.raises(DBAPIError):
        pipeline.run(
            source=Path("patients.csv"),
            source_system="hospital_a",
            source_type="csv",
        )

    assert session_factory.call_count == 3

    first_session.commit.assert_called_once()
    second_session.commit.assert_called_once()
    audit_session.commit.assert_called_once()

    first_session.rollback.assert_called_once()
    second_session.rollback.assert_called_once()
    audit_session.rollback.assert_not_called()

    assert save_run.call_count == 3

    failure_audit_arguments = save_run.call_args.kwargs

    assert failure_audit_arguments["status"] == "FAILED"
    assert failure_audit_arguments["session"] is audit_session
    assert "Database operation failed" in failure_audit_arguments["error_message"]

    pipeline._extract.assert_called_once()
    pipeline._profile.assert_called_once()
    pipeline._transform.assert_called_once()
    pipeline._validate.assert_called_once()

    assert pipeline._load.call_count == 2
