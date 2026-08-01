from dataclasses import dataclass


@dataclass(slots=True)
class ValidationIssue:
    """Represents a single validation failure."""
    row_index: int
    rule: str
    message: str