from unittest.mock import patch

import pandas as pd
from src.profiling.report import DataQualityReport

from src.profiling.profiler import DataProfiler
from src.validate.result import ValidationResult


def test_report_logs_dataset_and_validation_metrics():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", "P002", None, "P004"],
            "gender": ["M", "F", "M", "M"],
        }
    )

    profile = DataProfiler().profile(dataframe)

    validation = ValidationResult(
        valid_data=dataframe.iloc[[0, 1]].copy(),
        invalid_data=dataframe.iloc[[2, 3]].copy(),
        report={
            "missing_patient_id": 1,
            "invalid_gender": 1,
        },
        issues=[],
    )

    with patch("src.profiling.report.logger.info") as mock_info:
        DataQualityReport.log(
            source_system="hospital_a",
            profile=profile,
            validation=validation,
        )

    logged_messages = [
        " ".join(str(argument) for argument in call.args)
        for call in mock_info.call_args_list
    ]

    report_text = "\n".join(logged_messages)

    assert "DATA QUALITY REPORT" in report_text
    assert "hospital_a" in report_text
    assert "Extracted records" in report_text
    assert "4" in report_text
    assert "Missing values" in report_text
    assert "patient_id" in report_text
    assert "Duplicate rows" in report_text
    assert "Valid records" in report_text
    assert "Rejected records" in report_text
    assert "Validation issues" in report_text
    assert "missing_patient_id" in report_text
    assert "invalid_gender" in report_text


def test_report_distinguishes_rejected_records_from_validation_issues():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", None, "P003"],
            "gender": ["M", "X", "F"],
        }
    )

    profile = DataProfiler().profile(dataframe)

    validation = ValidationResult(
        valid_data=dataframe.iloc[[0]].copy(),
        invalid_data=dataframe.iloc[[1, 2]].copy(),
        report={
            "missing_patient_id": 1,
            "invalid_gender": 2,
        },
        issues=[],
    )

    with patch("src.profiling.report.logger.info") as mock_info:
        DataQualityReport.log(
            source_system="hospital_b",
            profile=profile,
            validation=validation,
        )

    logged_messages = [
        " ".join(str(argument) for argument in call.args)
        for call in mock_info.call_args_list
    ]

    report_text = "\n".join(logged_messages)

    assert "Rejected records" in report_text
    assert "Validation issues" in report_text
    assert "Rejected records    : 2" in report_text
    assert "Validation issues   : 3" in report_text
    assert "missing_patient_id: 1" in report_text
    assert "invalid_gender: 2" in report_text
