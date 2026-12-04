from pathlib import Path

from src.database.init_db import create_database
from src.pipeline.orchestrator import ETLOrchestrator


def main():
    create_database()

    orchestrator = ETLOrchestrator(
        config_path=Path("config/sources.yaml"),
    )

    results = orchestrator.run_all()

    successful = sum(result.status == "SUCCESS" for result in results)

    failed = sum(result.status == "FAILED" for result in results)

    print("\nETL ORCHESTRATION SUMMARY")
    print("=" * 50)

    for result in results:
        print(f"\nSource: {result.source_system}")
        print(f"File: {result.source_file}")
        print(f"Status: {result.status}")
        print(f"Loaded records: {result.loaded_records}")

        if result.error_message:
            print(f"Error: {result.error_message}")

    print("\n" + "=" * 50)
    print(f"Total sources: {len(results)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print("=" * 50)


if __name__ == "__main__":
    main()
