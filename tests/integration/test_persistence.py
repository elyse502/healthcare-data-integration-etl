from pathlib import Path

import pandas as pd
import pytest
from sqlalchemy import select
from sqlalchemy.exc import DataError

from src.database.models import ETLRun, Patient, RejectedRecord
from src.pipeline.context import PipelineContext
from src.pipeline.etl_pipeline import ETLPipeline
from src.validate.issue import ValidationIssue
from src.validate.result import ValidationResult

pytestmark = pytest.mark.integration


def test_persist_saves_patients_rejections_and_etl_run(
    integration_session,
):
    patient_id = "INTEGRATION-TEST-001"
    source_system = "integration_hospital"

    valid_data = pd.DataFrame(
        [
            {
                "patient_id": patient_id,
                "full_name": "Integration Test Patient",
                "gender": "Male",
                "date_of_birth": pd.Timestamp("1995-04-12"),
                "phone_number": "+250788123456",
                "district": "Gasabo",
            }
        ]
    )

    invalid_data = pd.DataFrame(
        [
            {
                "patient_id": "INVALID-TEST-001",
                "full_name": "Rejected Test Patient",
                "gender": "Unknown",
                "date_of_birth": pd.Timestamp("1990-06-15"),
                "phone_number": "+250788654321",
                "district": "Kicukiro",
            }
        ],
        index=[1],
    )

    validation = ValidationResult(
        valid_data=valid_data,
        invalid_data=invalid_data,
        report={"invalid_gender": 1},
        issues=[
            ValidationIssue(
                row_index=1,
                rule="gender",
                message="Invalid gender value",
            )
        ],
    )

    context = PipelineContext(
        session=integration_session,
        extracted_records=2,
    )

    pipeline = ETLPipeline()

    pipeline._persist(
        validation=validation,
        source=Path("integration/patients.csv"),
        source_system=source_system,
        context=context,
    )

    patient = integration_session.scalar(
        select(Patient).where(Patient.patient_id == patient_id)
    )

    assert patient is not None
    assert patient.full_name == "Integration Test Patient"
    assert patient.gender == "Male"
    assert patient.date_of_birth.isoformat() == "1995-04-12"
    assert patient.phone_number == "+250788123456"
    assert patient.district == "Gasabo"

    run = integration_session.scalar(
        select(ETLRun).where(ETLRun.source_system == source_system)
    )

    assert run is not None
    assert run.status == "SUCCESS"
    assert Path(run.source_file) == Path("integration/patients.csv")
    assert run.extracted_records == 2
    assert run.loaded_records == 1
    assert run.error_message is None

    rejected = integration_session.scalar(
        select(RejectedRecord).where(RejectedRecord.etl_run_id == run.id)
    )

    assert rejected is not None
    assert rejected.source_system == source_system
    assert rejected.reason == "Invalid gender value"
    assert rejected.etl_run_id == run.id
    assert rejected.payload["patient_id"] == "INVALID-TEST-001"
    assert rejected.payload["gender"] == "Unknown"
    assert rejected.payload["date_of_birth"] == "1990-06-15T00:00:00"

    assert len(run.rejected_records) == 1
    assert run.rejected_records[0].id == rejected.id

    assert context.loaded_records == 1


def test_persist_rolls_back_all_records_after_database_error(
    integration_session,
):
    source_system = "integration_failure_hospital"
    patient_id = "INTEGRATION-FAILURE-001"

    valid_data = pd.DataFrame(
        [
            {
                "patient_id": patient_id,
                "full_name": "Rollback Test Patient",
                "gender": "Female",
                "date_of_birth": pd.Timestamp("1998-08-20"),
                "phone_number": "+250788111222",
                "district": "Gasabo",
            }
        ]
    )

    invalid_data = pd.DataFrame(
        [
            {
                "patient_id": "INVALID-FAILURE-001",
                "full_name": "Rejected Patient",
                "gender": "Unknown",
                "date_of_birth": pd.Timestamp("1990-06-15"),
                "phone_number": "+250788333444",
                "district": "Kicukiro",
            }
        ],
        index=[1],
    )

    validation = ValidationResult(
        valid_data=valid_data,
        invalid_data=invalid_data,
        report={"invalid_gender": 1},
        issues=[
            ValidationIssue(
                row_index=1,
                rule="gender",
                message="X" * 256,
            )
        ],
    )

    context = PipelineContext(
        session=integration_session,
        extracted_records=2,
    )

    pipeline = ETLPipeline()

    with pytest.raises(DataError):
        pipeline._persist(
            validation=validation,
            source=Path("integration/failure.csv"),
            source_system=source_system,
            context=context,
        )

    integration_session.rollback()

    patient = integration_session.scalar(
        select(Patient).where(Patient.patient_id == patient_id)
    )

    run = integration_session.scalar(
        select(ETLRun).where(ETLRun.source_system == source_system)
    )

    rejected = integration_session.scalar(
        select(RejectedRecord).where(RejectedRecord.source_system == source_system)
    )

    assert patient is None
    assert run is None
    assert rejected is None
