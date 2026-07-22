from pathlib import Path

from src.extract.factory import ExtractorFactory
from src.profiling.profiler import DataProfiler


class ETLPipeline:
    """Coordinates the ETL workflow."""

    def __init__(self):
        self.profiler = DataProfiler()

    def run(self, source: Path):
        extractor = ExtractorFactory.create(source)

        dataframe = extractor.extract(source)

        profile = self.profiler.profile(dataframe)

        print(profile)

        return dataframe