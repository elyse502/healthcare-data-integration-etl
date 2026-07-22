from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd


class BaseExtractor(ABC):
    """Abstract base class for all extractors."""

    @abstractmethod
    def extract(self, source: Path) -> pd.DataFrame:
        """Read data from a source and return a DataFrame."""
        raise NotImplementedError