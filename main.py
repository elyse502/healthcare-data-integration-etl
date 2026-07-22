from pathlib import Path

from src.pipeline.etl_pipeline import ETLPipeline


def main():
    pipeline = ETLPipeline()

    pipeline.run(
        Path("data/raw/hospital_a/patients.csv")
    )


if __name__ == "__main__":
    main()