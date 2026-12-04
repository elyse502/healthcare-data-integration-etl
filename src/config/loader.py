
from pathlib import Path

import yaml


class SourceConfigLoader:
    """Loads and validates ETL source configuration from YAML."""

    SUPPORTED_FORMATS = {
        "csv": {".csv"},
        "xlsx": {".xlsx", ".xls"},
        "json": {".json"},
    }

    def __init__(self, config_path: Path):
        self.config_path = Path(config_path)

    def load(self) -> dict:
        """Load and validate all configured sources."""

        try:
            with self.config_path.open(
                "r",
                encoding="utf-8",
            ) as file:
                config = yaml.safe_load(file)

        except yaml.YAMLError as error:
            raise ValueError(
                f"Invalid YAML configuration: {error}"
            ) from error

        if not isinstance(config, dict):
            raise ValueError(
                "Configuration must contain a YAML mapping."
            )

        sources = config.get("sources")

        if not isinstance(sources, dict) or not sources:
            raise ValueError(
                "Configuration must define at least one source."
            )

        for source_system, source_config in sources.items():
            self._validate_source(
                source_system,
                source_config,
            )

        return config

    def _validate_source(
        self,
        source_system: str,
        source_config: dict,
    ) -> None:
        """Validate an individual source configuration."""

        if not isinstance(source_system, str) or not source_system.strip():
            raise ValueError(
                "Every source must have a valid name."
            )

        if not isinstance(source_config, dict):
            raise ValueError(
                f"Configuration for '{source_system}' must be a mapping."
            )

        source_type = source_config.get("type")
        source_path = source_config.get("path")

        if not isinstance(source_type, str) or not source_type.strip():
            raise ValueError(
                f"Missing or invalid type for '{source_system}'."
            )

        source_type = source_type.lower()

        if source_type not in self.SUPPORTED_FORMATS:
            raise ValueError(
                f"Unsupported source type '{source_type}' "
                f"for '{source_system}'."
            )

        if not isinstance(source_path, str) or not source_path.strip():
            raise ValueError(
                f"Missing or invalid path for '{source_system}'."
            )

        extension = Path(source_path).suffix.lower()

        allowed_extensions = self.SUPPORTED_FORMATS[source_type]

        if extension not in allowed_extensions:
            raise ValueError(
                f"File extension '{extension}' does not match "
                f"source type '{source_type}' for '{source_system}'."
            )

    def get_source(self, source_system: str) -> dict:
        """Return configuration for a specific source."""

        config = self.load()
        sources = config["sources"]

        if source_system not in sources:
            raise ValueError(
                f"Unknown source system: {source_system}"
            )

        return sources[source_system]
