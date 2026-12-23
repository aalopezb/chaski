"""Activar la extensión PostGIS

Revision ID: 0001
Revises:
Create Date: 2026-12-21
"""

from collections.abc import Sequence

from alembic import op

revision: str = "0001"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS postgis")


def downgrade() -> None:
    # No se borra la extensión: otras bases o tablas del sistema pueden usarla.
    pass
