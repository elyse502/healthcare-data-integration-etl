from pathlib import Path

from src.database.init_db import create_database
from src.pipeline.etl_pipeline import ETLPipeline


def main():
    # Create tables first
    create_database()
    
    pipeline = ETLPipeline()

    dataframe = pipeline.run(
        source=Path("data/raw/hospital_c/patients.json"),
        source_system="hospital_c",
    )

    print("\nPreview:")
    print(dataframe.head())


if __name__ == "__main__":
    main()