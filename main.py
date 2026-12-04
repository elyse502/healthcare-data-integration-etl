from pathlib import Path

from src.database.init_db import create_database
from src.pipeline.etl_pipeline import ETLPipeline


def main():
    # Create tables first
    create_database()

    pipeline = ETLPipeline()

    dataframe = pipeline.run(
        source=Path("data/raw/hospital_a/patients.csv"),
        source_system="hospital_a",
        source_type="csv",
    )

    if dataframe is not None:
        print("\nPreview:")
        print(dataframe.head())


if __name__ == "__main__":
    main()
