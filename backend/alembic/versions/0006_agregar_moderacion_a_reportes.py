"""Agregar moderado_por a reportes

Revision ID: 0006
Revises: 0005
Create Date: 2026-12-28
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0006"
down_revision: str | Sequence[str] | None = "0005"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("reportes", sa.Column("moderado_por", sa.Uuid(), nullable=True))


def downgrade() -> None:
    op.drop_column("reportes", "moderado_por")
