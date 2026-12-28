"""Arma los casos de uso de Reportes con sus adaptadores reales."""

from fastapi import Depends
from sqlalchemy.orm import Session

from app.reportes.application.consultar_cercanos import ConsultarReportesCercanos
from app.reportes.application.crear_reporte import CrearReporte
from app.reportes.infrastructure.canal_websocket import CanalDeReportes
from app.reportes.infrastructure.repositorio_sqlalchemy import RepositorioDeReportesSQLAlchemy
from app.shared.infrastructure.database import get_db

# Uno solo para toda la aplicación: guarda quién está conectado.
_canal = CanalDeReportes()


def get_canal() -> CanalDeReportes:
    return _canal


def get_repositorio_reportes(db: Session = Depends(get_db)):
    return RepositorioDeReportesSQLAlchemy(db)


def get_crear_reporte(repositorio=Depends(get_repositorio_reportes)) -> CrearReporte:
    return CrearReporte(repositorio)


def get_consultar_cercanos(
    repositorio=Depends(get_repositorio_reportes),
) -> ConsultarReportesCercanos:
    return ConsultarReportesCercanos(repositorio)
