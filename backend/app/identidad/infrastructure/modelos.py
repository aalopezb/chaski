"""Tabla `estudiantes` en PostgreSQL."""

import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.infrastructure.database import Base


class EstudianteModelo(Base):
    __tablename__ = "estudiantes"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50))
    apellido: Mapped[str] = mapped_column(String(50))
    correo: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    hash_contrasena: Mapped[str] = mapped_column(String(255))
    hash_codigo_dactilar: Mapped[str] = mapped_column(String(255))
    verificado: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
