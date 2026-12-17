import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    database_host: str
    database_port: int
    database_name: str
    database_user: str
    database_password: str
    db_max_retries: int
    db_retry_base_delay: float
    db_retry_max_delay: float


settings = Settings(
    database_host=os.getenv("DATABASE_HOST", "localhost"),
    database_port=int(os.getenv("DATABASE_PORT", 5432)),
    database_name=os.getenv("DATABASE_NAME", "healthcare_dw"),
    database_user=os.getenv("DATABASE_USER", "postgres"),
    database_password=os.getenv("DATABASE_PASSWORD", ""),
    db_max_retries=int(os.getenv("DB_MAX_RETRIES", 3)),
    db_retry_base_delay=float(os.getenv("DB_RETRY_BASE_DELAY", 1.0)),
    db_retry_max_delay=float(os.getenv("DB_RETRY_MAX_DELAY", 8.0)),
)
