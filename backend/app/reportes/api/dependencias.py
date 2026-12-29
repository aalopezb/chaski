"""Arma los casos de uso de Reportes con sus adaptadores reales."""

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config import get_settings
from app.identidad.api.dependencias import get_estudiante_actual
from app.identidad.domain.estudiante import Estudiante
from app.reportes.application.consultar_cercanos import ConsultarReportesCercanos
from app.reportes.application.crear_reporte import CrearReporte
from app.reportes.application.marcar_falso import MarcarReporteFalso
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


def get_marcar_falso(repositorio=Depends(get_repositorio_reportes)) -> MarcarReporteFalso:
    return MarcarReporteFalso(repositorio)


def get_moderador(
    estudiante: Estudiante = Depends(get_estudiante_actual), ajustes=Depends(get_settings)
) -> Estudiante:
    """Deja pasar solo a los correos de MODERADORES (archivo .env)."""
    moderadores = {correo.strip().lower() for correo in ajustes.moderadores.split(",")}
    if estudiante.correo.valor not in moderadores:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Solo moderación puede retirar reportes")
    return estudiante
