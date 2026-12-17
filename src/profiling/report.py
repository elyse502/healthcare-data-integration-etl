from src.logging.logger import logger
from src.profiling.profiler import DatasetProfile
from src.validate.result import ValidationResult


class DataQualityReport:
    """Logs consolidated dataset profiling and validation metrics."""

    @staticmethod
    def log(
        source_system: str,
        profile: DatasetProfile,
        validation: ValidationResult,
    ) -> None:
        validation_issues = sum(validation.report.values())

        report_lines = [
            "=" * 60,
            "DATA QUALITY REPORT",
            "=" * 60,
            f"Source system       : {source_system}",
            f"Extracted records   : {profile.rows}",
            f"Number of columns   : {profile.columns}",
            "",
            "Missing values:",
        ]

        for column, count in profile.missing_values.items():
            report_lines.append(f"  {column}: {count}")

        report_lines.extend(
            [
                f"Duplicate rows      : {profile.duplicate_rows}",
                f"Valid records       : {len(validation.valid_data)}",
                f"Rejected records    : {len(validation.invalid_data)}",
                f"Validation issues   : {validation_issues}",
                "",
                "Validation issues by rule:",
            ]
        )

        for rule, count in validation.report.items():
            report_lines.append(f"  {rule}: {count}")

        report_lines.append("=" * 60)

        for line in report_lines:
            logger.info("%s", line)
