from dataclasses import dataclass


@dataclass(frozen=True)
class ValidationRule:
    name: str
    description: str
    

PATIENT_ID_REQUIRED = ValidationRule(
    name="patient_id_required",
    description="Patient ID must not be missing.",
)

VALID_GENDER = ValidationRule(
    name="valid_gender",
    description="Gender must be Male or Female.",
)

VALID_DATE_OF_BIRTH = ValidationRule(
    name="valid_date_of_birth",
    description="Date of birth must be a valid date.",
)