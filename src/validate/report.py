class ValidationReport:
    @staticmethod
    def print(results: dict) -> None:
        print("\nValidation Report")
        print("-" * 30)

        for rule, count in results.items():
            print(f"{rule}: {count}")