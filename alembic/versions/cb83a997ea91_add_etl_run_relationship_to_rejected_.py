"""add etl run relationship to rejected records

Revision ID: cb83a997ea91
Revises: 8eca51f2ffad
Create Date: 2026-12-04 14:47:53.355249

"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "cb83a997ea91"
down_revision: Union[str, Sequence[str], None] = "8eca51f2ffad"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.add_column(
        "rejected_records",
        sa.Column("etl_run_id", sa.Integer(), nullable=True),
    )

    op.create_index(
        "ix_rejected_records_etl_run_id",
        "rejected_records",
        ["etl_run_id"],
        unique=False,
    )

    op.create_foreign_key(
        "fk_rejected_records_etl_run_id_etl_runs",
        "rejected_records",
        "etl_runs",
        ["etl_run_id"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_constraint(
        "fk_rejected_records_etl_run_id_etl_runs",
        "rejected_records",
        type_="foreignkey",
    )

    op.drop_index(
        "ix_rejected_records_etl_run_id",
        table_name="rejected_records",
    )

    op.drop_column("rejected_records", "etl_run_id")
