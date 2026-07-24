from pathlib import Path

from src.pipeline.etl_pipeline import ETLPipeline


def main():
    pipeline = ETLPipeline()

    dataframe = pipeline.run(
        source=Path("data/raw/hospital_a/patients.csv"),
        source_system="hospital_a",
    )

    print("\nPreview:")
    print(dataframe.head())


if __name__ == "__main__":
    main()