import os

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session
from sqlalchemy.pool import NullPool

from src.config.settings import settings
from src.database.connection import DATABASE_URL

EXPECTED_DATABASE = "healthcare_dw_migration_test"
EXPECTED_ALEMBIC_REVISION = "cb83a997ea91"


@pytest.fixture
def integration_session():
    """Provide an isolated PostgreSQL session for integration tests."""

    if os.getenv("RUN_POSTGRES_INTEGRATION") != "1":
        pytest.skip(
            "Set RUN_POSTGRES_INTEGRATION=1 to run PostgreSQL integration tests."
        )

    if settings.database_name != EXPECTED_DATABASE:
        pytest.fail(
            "Integration tests require DATABASE_NAME="
            f"{EXPECTED_DATABASE!r}. "
            f"Current setting: {settings.database_name!r}"
        )

    test_engine = create_engine(
        DATABASE_URL,
        poolclass=NullPool,
    )

    try:
        with test_engine.connect() as connection:
            outer_transaction = connection.begin()
            session = None

            try:
                actual_database = connection.scalar(text("SELECT current_database()"))

                if actual_database != EXPECTED_DATABASE:
                    pytest.fail(
                        f"Connected to an unexpected database: {actual_database!r}"
                    )

                current_revision = connection.scalar(
                    text("SELECT version_num FROM alembic_version")
                )

                if current_revision != EXPECTED_ALEMBIC_REVISION:
                    pytest.fail(
                        "Unexpected Alembic revision. "
                        f"Expected {EXPECTED_ALEMBIC_REVISION!r}, "
                        f"received {current_revision!r}."
                    )

                session = Session(
                    bind=connection,
                    autoflush=False,
                    join_transaction_mode="create_savepoint",
                )

                yield session

            finally:
                if session is not None:
                    session.close()

                if outer_transaction.is_active:
                    outer_transaction.rollback()

    finally:
        test_engine.dispose()
