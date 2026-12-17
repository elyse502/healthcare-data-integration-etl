import pytest
from sqlalchemy import text

pytestmark = pytest.mark.integration


def test_integration_database_connection(integration_session):
    database_name = integration_session.scalar(text("SELECT current_database()"))

    revision = integration_session.scalar(
        text("SELECT version_num FROM alembic_version")
    )

    assert database_name == "healthcare_dw_migration_test"
    assert revision == "cb83a997ea91"
