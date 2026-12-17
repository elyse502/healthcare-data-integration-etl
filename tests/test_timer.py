import pytest

from src.monitoring.timer import StageTimer


def test_measure_records_successful_operation_duration(monkeypatch):
    timer = StageTimer()
    timestamps = iter([10.0, 12.5])

    monkeypatch.setattr(
        "src.monitoring.timer.perf_counter",
        lambda: next(timestamps),
    )

    result = timer.measure("extraction", lambda: "data")

    assert result == "data"
    assert timer.timings["extraction"] == 2.5
    assert timer.total_time == 2.5


def test_measure_records_duration_when_operation_fails(monkeypatch):
    timer = StageTimer()
    timestamps = iter([10.0, 12.0])

    monkeypatch.setattr(
        "src.monitoring.timer.perf_counter",
        lambda: next(timestamps),
    )

    def failing_operation():
        raise ValueError("Extraction failed")

    with pytest.raises(ValueError, match="Extraction failed"):
        timer.measure("extraction", failing_operation)

    assert timer.timings["extraction"] == 2.0
    assert timer.total_time == 2.0


def test_summary_includes_failed_stage_duration(monkeypatch):
    timer = StageTimer()
    timestamps = iter([10.0, 11.5])

    monkeypatch.setattr(
        "src.monitoring.timer.perf_counter",
        lambda: next(timestamps),
    )

    def failing_operation():
        raise RuntimeError("Transformation failed")

    with pytest.raises(RuntimeError):
        timer.measure("transformation", failing_operation)

    summary = timer.summary()

    assert "transformation" in summary
    assert "1.500 s" in summary
    assert "Total" in summary
