from abc import ABC, abstractmethod
import pandas as pd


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