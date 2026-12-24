"""Crear tabla estudiantes

Revision ID: 0003
Revises: 0002
Create Date: 2026-12-21
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003"
down_revision: str | Sequence[str] | None = "0002"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "estudiantes",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("nombre", sa.String(length=50), nullable=False),
        sa.Column("apellido", sa.String(length=50), nullable=False),
        sa.Column("correo", sa.String(length=120), nullable=False),
        sa.Column("hash_contrasena", sa.String(length=255), nullable=False),
        sa.Column("hash_codigo_dactilar", sa.String(length=255), nullable=False),
        sa.Column("verificado", sa.Boolean(), server_default=sa.text("false"), nullable=False),
        sa.Column(
            "creado_en",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
    )
    op.create_index("ix_estudiantes_correo", "estudiantes", ["correo"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_estudiantes_correo", table_name="estudiantes")
    op.drop_table("estudiantes")
