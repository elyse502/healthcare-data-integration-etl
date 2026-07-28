from abc import ABC, abstractmethod

import pandas as pd


class ValidationRule(ABC):
    """Base class for all validation rules."""
    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable rule name."""

    @abstractmethod
    def check(self, dataframe: pd.DataFrame) -> pd.Series:
        """
        Return a boolean mask.

        True means the row violates this rule.
        """