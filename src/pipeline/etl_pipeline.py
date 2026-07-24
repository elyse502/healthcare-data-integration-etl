from pathlib import Path

from src.extract.factory import ExtractorFactory
from src.profiling.profiler import DataProfiler
from src.transform.standardizer import DataStandardizer
from src.transform.cleaners import DataCleaner
from src.validate.validator import DataValidator
from src.validate.report import ValidationReport


class ETLPipeline:
    """Coordinates the ETL workflow."""

    def __init__(self):
        self.profiler = DataProfiler()
        self.standardizer = DataStandardizer()
        self.cleaner = DataCleaner()
        self.validator = DataValidator()

    def run(self, source: Path, source_system: str):
        extractor = ExtractorFactory.create(source)

        dataframe = extractor.extract(source)

        profile = self.profiler.profile(dataframe)
        print(profile)

        dataframe = self.standardizer.standardize(
            dataframe,
            source_system=source_system,
        )
        
        dataframe = self.cleaner.clean_gender(dataframe)

        dataframe = self.cleaner.clean_date_of_birth(dataframe)
        
        validation_results = self.validator.validate(dataframe)

        ValidationReport.print(validation_results)

        print("\nStandardized columns:")
        print(dataframe.columns.tolist())

        return dataframe