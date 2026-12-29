"""Tabla `reportes` en PostgreSQL con una columna geográfica de PostGIS."""

import uuid
from datetime import datetime

from geoalchemy2 import Geography
from sqlalchemy import Boolean, DateTime, Enum, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.reporte import MAX_CARACTERES_DESCRIPCION
from app.shared.infrastructure.database import Base


class ReporteModelo(Base):
    __tablename__ = "reportes"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    # Sin llave foránea a estudiantes a propósito: cada contexto es dueño de sus tablas.
    autor_id: Mapped[uuid.UUID] = mapped_column(index=True)
    categoria: Mapped[Categoria] = mapped_column(
        Enum(
            Categoria,
            name="categoria_reporte",
            values_callable=lambda enum: [c.value for c in enum],
        )
    )
    descripcion: Mapped[str | None] = mapped_column(String(MAX_CARACTERES_DESCRIPCION))
    # geography mide distancias en metros sobre la Tierra (lo que necesita ST_DWithin).
    # spatial_index=True crea un índice GiST para las búsquedas por cercanía.
    ubicacion: Mapped[str] = mapped_column(
        Geography(geometry_type="POINT", srid=4326, spatial_index=True)
    )
    creado_en: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), index=True
    )
    activo: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")
    # Estudiante moderador que lo marcó como falso. Vacío en los reportes normales.
    moderado_por: Mapped[uuid.UUID | None] = mapped_column()
