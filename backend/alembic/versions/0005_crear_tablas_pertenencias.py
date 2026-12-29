"""Crear tablas rastreadores y ubicaciones

Revision ID: 0005
Revises: 0004
Create Date: 2026-12-28
"""

from collections.abc import Sequence

import geoalchemy2
import sqlalchemy as sa
from alembic import op

revision: str = "0005"
down_revision: str | Sequence[str] | None = "0004"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "rastreadores",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("codigo", sa.String(length=8), nullable=False, unique=True),
        sa.Column("dueno_id", sa.Uuid(), nullable=False),
        sa.Column("nombre_pertenencia", sa.String(length=40), nullable=False),
        sa.Column(
            "creado_en",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
    )
    op.create_index("ix_rastreadores_dueno_id", "rastreadores", ["dueno_id"])
    op.create_table(
        "ubicaciones",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "rastreador_id",
            sa.Uuid(),
            sa.ForeignKey("rastreadores.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "punto",
            geoalchemy2.Geography(geometry_type="POINT", srid=4326, spatial_index=False),
            nullable=False,
        ),
        sa.Column("bateria", sa.SmallInteger(), nullable=False),
        sa.Column("registrada_en", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint(
            "rastreador_id", "registrada_en", name="uq_ubicaciones_rastreador_fecha"
        ),
    )


def downgrade() -> None:
    op.drop_table("ubicaciones")
    op.drop_index("ix_rastreadores_dueno_id", table_name="rastreadores")
    op.drop_table("rastreadores")
