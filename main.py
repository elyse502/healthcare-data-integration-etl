from src.database.init_db import create_database

from pathlib import Path

from src.extract.factory import ExtractorFactory


source = Path("data/raw/hospital_a/patients.csv")

extractor = ExtractorFactory.create(source)

df = extractor.extract(source)

print(df.head())

def main():
    create_database()
    print("Database schema created successfully.")


if __name__ == "__main__":
    main()