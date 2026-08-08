from pathlib import Path
import yaml


class SourceConfigLoader:
    """Loads ETL source configuration from YAML."""
    def __init__(self, config_path: Path):
        self.config_path = config_path

    def load(self) -> dict:
        with self.config_path.open("r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    def get_source(self, source_system: str) -> dict:
        config = self.load()

        sources = config.get("sources", {})

        if source_system not in sources:
            raise ValueError(
                f"Unknown source system: {source_system}"
            )

        return sources[source_system]