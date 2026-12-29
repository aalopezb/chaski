"""Registro de todos los modelos SQLAlchemy.

Alembic importa este módulo para conocer las tablas. Cuando un contexto agregue
modelos nuevos, se importan aquí.
"""

from app.identidad.infrastructure.modelos import CodigoVerificacionModelo, EstudianteModelo
from app.pertenencias.infrastructure.modelos import RastreadorModelo, UbicacionModelo
from app.reportes.infrastructure.modelos import ReporteModelo
from app.shared.infrastructure.database import Base

__all__ = [
    "Base",
    "CodigoVerificacionModelo",
    "EstudianteModelo",
    "RastreadorModelo",
    "ReporteModelo",
    "UbicacionModelo",
]
