from abc import ABC, abstractmethod
import pandas as pd
from src.validate.issue import ValidationIssue


class ValidationRule(ABC):
    """Base class for every validation rule."""
    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable validation message."""

    @abstractmethod
    def check(self, dataframe: pd.DataFrame) -> pd.Series:
        """
        Return a boolean mask.

        True means the row violates this rule.
        """
    
    def build_issue(
        self,
        row_index: int,
    ):
        return ValidationIssue(
            row_index=row_index,
            rule=self.__class__.__name__,
            message=self.name,
        )