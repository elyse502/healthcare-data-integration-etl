from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()


@dataclass(frozen=True)
class Settings:
    database_host: str
    database_port: int
    database_name: str
    database_user: str
    database_password: str


settings = Settings(
    database_host=os.getenv("DATABASE_HOST", "localhost"),
    database_port=int(os.getenv("DATABASE_PORT", 5432)),
    database_name=os.getenv("DATABASE_NAME", "healthcare_dw"),
    database_user=os.getenv("DATABASE_USER", "postgres"),
    database_password=os.getenv("DATABASE_PASSWORD", ""),
)