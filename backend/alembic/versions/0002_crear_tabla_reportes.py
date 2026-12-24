"""Crear tabla reportes con columna geográfica

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-21
"""

from collections.abc import Sequence

import geoalchemy2
import sqlalchemy as sa
from alembic import op

revision: str = "0002"
down_revision: str | Sequence[str] | None = "0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

categoria_reporte = sa.Enum("rojo", "amarillo", "verde", "gris", name="categoria_reporte")


def upgrade() -> None:
    op.create_table(
        "reportes",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("autor_id", sa.Uuid(), nullable=False),
        sa.Column("categoria", categoria_reporte, nullable=False),
        sa.Column("descripcion", sa.String(length=280), nullable=True),
        sa.Column(
            "ubicacion",
            geoalchemy2.Geography(geometry_type="POINT", srid=4326, spatial_index=False),
            nullable=False,
        ),
        sa.Column(
            "creado_en",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("activo", sa.Boolean(), server_default=sa.text("true"), nullable=False),
    )
    op.create_index("ix_reportes_autor_id", "reportes", ["autor_id"])
    op.create_index("ix_reportes_creado_en", "reportes", ["creado_en"])
    op.create_index(
        "idx_reportes_ubicacion", "reportes", ["ubicacion"], postgresql_using="gist"
    )


def downgrade() -> None:
    op.drop_index("idx_reportes_ubicacion", table_name="reportes", postgresql_using="gist")
    op.drop_index("ix_reportes_creado_en", table_name="reportes")
    op.drop_index("ix_reportes_autor_id", table_name="reportes")
    op.drop_table("reportes")
    categoria_reporte.drop(op.get_bind(), checkfirst=True)
