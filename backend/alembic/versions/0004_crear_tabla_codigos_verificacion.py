"""Crear tabla codigos_verificacion

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-21
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0004"
down_revision: str | Sequence[str] | None = "0003"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "codigos_verificacion",
        sa.Column(
            "estudiante_id",
            sa.Uuid(),
            sa.ForeignKey("estudiantes.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column("hash_codigo", sa.String(length=255), nullable=False),
        sa.Column("expira_en", sa.DateTime(timezone=True), nullable=False),
        sa.Column("intentos_fallidos", sa.Integer(), server_default=sa.text("0"), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("codigos_verificacion")
