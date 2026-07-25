from time import perf_counter


class StageTimer:
    """Measures execution time for ETL stages."""
    def __init__(self):
        self._timings: dict[str, float] = {}

    def measure(self, stage_name: str, operation):
        """
        Execute an operation and record its execution time.

        Args:
            stage_name: Name of the ETL stage.
            operation: Callable representing the stage.

        Returns:
            Whatever the callable returns.
        """

        start = perf_counter()

        result = operation()

        elapsed = perf_counter() - start

        self._timings[stage_name] = elapsed

        return result

    @property
    def timings(self):
        return self._timings
    
    def summary(self) -> str:
        """Return a formatted execution summary."""
        total = sum(self._timings.values())

        lines = [
            "=" * 60,
            "ETL EXECUTION SUMMARY",
            "=" * 60,
            "",
        ]

        for stage, duration in self._timings.items():
            lines.append(
                f"{stage:<18}: {duration:.3f} s"
            )

        lines.extend(
            [
                "",
                "-" * 60,
                f"{'Total':<18}: {total:.3f} s",
                "=" * 60,
            ]
        )

        return "\n".join(lines)
    
    @property
    def total_time(self) -> float:
        return sum(self._timings.values())