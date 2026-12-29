"""Tablas `rastreadores` y `ubicaciones` en PostgreSQL con PostGIS."""

import uuid
from datetime import datetime

from geoalchemy2 import Geography
from sqlalchemy import DateTime, ForeignKey, SmallInteger, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.pertenencias.domain.rastreador import MAX_CARACTERES_NOMBRE
from app.shared.infrastructure.database import Base


class RastreadorModelo(Base):
    __tablename__ = "rastreadores"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    codigo: Mapped[str] = mapped_column(String(8), unique=True)
    # Sin llave foránea a estudiantes a propósito: cada contexto es dueño de sus tablas.
    dueno_id: Mapped[uuid.UUID] = mapped_column(index=True)
    nombre_pertenencia: Mapped[str] = mapped_column(String(MAX_CARACTERES_NOMBRE))
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class UbicacionModelo(Base):
    __tablename__ = "ubicaciones"
    # Evita duplicados y sirve de índice para pedir las últimas ubicaciones de un rastreador.
    __table_args__ = (
        UniqueConstraint("rastreador_id", "registrada_en", name="uq_ubicaciones_rastreador_fecha"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    rastreador_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("rastreadores.id", ondelete="CASCADE")
    )
    punto: Mapped[str] = mapped_column(
        Geography(geometry_type="POINT", srid=4326, spatial_index=False)
    )
    bateria: Mapped[int] = mapped_column(SmallInteger)
    registrada_en: Mapped[datetime] = mapped_column(DateTime(timezone=True))
