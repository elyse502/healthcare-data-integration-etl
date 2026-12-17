from unittest.mock import MagicMock

import pandas as pd

from src.pipeline.orchestrator import ETLOrchestrator


def create_test_config(tmp_path):
    config_directory = tmp_path / "config"
    config_directory.mkdir()

    config_path = config_directory / "sources.yaml"

    config_path.write_text(
        """
sources:
  hospital_a:
    type: csv
    path: data/raw/hospital_a/patients.csv

  hospital_b:
    type: xlsx
    path: data/raw/hospital_b/patients.xlsx

  hospital_c:
    type: json
    path: data/raw/hospital_c/patients.json
""",
        encoding="utf-8",
    )

    return config_path


def test_orchestrator_processes_all_configured_sources(tmp_path):
    config_path = create_test_config(tmp_path)

    pipeline = MagicMock()

    pipeline.run.side_effect = [
        pd.DataFrame({"patient_id": ["001", "002"]}),
        pd.DataFrame({"patient_id": ["003"]}),
        pd.DataFrame({"patient_id": ["004", "005", "006"]}),
    ]

    orchestrator = ETLOrchestrator(
        config_path=config_path,
        pipeline=pipeline,
    )

    results = orchestrator.run_all()

    assert len(results) == 3

    assert [result.source_system for result in results] == [
        "hospital_a",
        "hospital_b",
        "hospital_c",
    ]

    assert all(result.status == "SUCCESS" for result in results)

    assert [result.loaded_records for result in results] == [
        2,
        1,
        3,
    ]

    assert pipeline.run.call_count == 3


def test_orchestrator_continues_after_source_failure(tmp_path):
    config_path = create_test_config(tmp_path)

    pipeline = MagicMock()

    pipeline.run.side_effect = [
        pd.DataFrame({"patient_id": ["001"]}),
        RuntimeError("Hospital B extraction failed"),
        pd.DataFrame({"patient_id": ["003", "004"]}),
    ]

    orchestrator = ETLOrchestrator(
        config_path=config_path,
        pipeline=pipeline,
    )

    results = orchestrator.run_all()

    assert len(results) == 3

    assert results[0].status == "SUCCESS"
    assert results[0].loaded_records == 1

    assert results[1].status == "FAILED"
    assert results[1].loaded_records == 0
    assert results[1].error_message == ("Hospital B extraction failed")

    assert results[2].status == "SUCCESS"
    assert results[2].loaded_records == 2

    assert pipeline.run.call_count == 3


def test_orchestrator_resolves_relative_source_paths(tmp_path):
    config_path = create_test_config(tmp_path)

    orchestrator = ETLOrchestrator(
        config_path=config_path,
        pipeline=MagicMock(),
    )

    source_path = orchestrator._resolve_source_path("data/raw/hospital_a/patients.csv")

    expected_path = tmp_path / "data/raw/hospital_a/patients.csv"

    assert source_path == expected_path
    assert source_path.is_absolute()


def test_orchestrator_logs_execution_summary(monkeypatch, tmp_path):
    config_path = create_test_config(tmp_path)

    pipeline = MagicMock()
    pipeline.run.side_effect = [
        pd.DataFrame({"patient_id": ["001", "002"]}),
        RuntimeError("Hospital B extraction failed"),
        pd.DataFrame({"patient_id": ["003"]}),
    ]

    logger_mock = MagicMock()

    monkeypatch.setattr(
        "src.pipeline.orchestrator.logger",
        logger_mock,
    )

    orchestrator = ETLOrchestrator(
        config_path=config_path,
        pipeline=pipeline,
    )

    results = orchestrator.run_all()

    assert len(results) == 3

    summary_calls = [
        call
        for call in logger_mock.info.call_args_list
        if call.args and call.args[0] == "\n%s"
    ]

    assert len(summary_calls) == 1

    summary = summary_calls[0].args[1]

    assert "MULTI-SOURCE ETL EXECUTION SUMMARY" in summary
    assert "Total sources       : 3" in summary
    assert "Successful sources  : 2" in summary
    assert "Failed sources      : 1" in summary
    assert "Total loaded records: 3" in summary
    assert summary.endswith("=" * 60)
