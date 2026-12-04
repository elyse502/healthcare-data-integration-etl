from datetime import UTC

from src.monitoring.run_tracker import ETLRunTracker


def test_tracker_uses_timezone_aware_utc_timestamps():
    tracker = ETLRunTracker()

    run = tracker.build(
        source_system="hospital_a",
        source_file="patients.csv",
        extracted=100,
        loaded=95,
        duration=2.5,
        status="SUCCESS",
    )

    assert tracker.started_at.tzinfo == UTC
    assert run.started_at.tzinfo == UTC
    assert run.completed_at.tzinfo == UTC


def test_tracker_records_execution_details():
    tracker = ETLRunTracker()

    run = tracker.build(
        source_system="hospital_b",
        source_file="patients.xlsx",
        extracted=120,
        loaded=115,
        duration=3.2,
        status="FAILED",
        error_message="Invalid source data",
    )

    assert run.source_system == "hospital_b"
    assert run.source_file == "patients.xlsx"
    assert run.extracted_records == 120
    assert run.loaded_records == 115
    assert run.duration_seconds == 3.2
    assert run.status == "FAILED"
    assert run.error_message == "Invalid source data"
