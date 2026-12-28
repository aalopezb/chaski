"""Endpoints de Reportes: /reportes/..."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.identidad.api.dependencias import get_estudiante_actual
from app.identidad.domain.estudiante import Estudiante
from app.reportes.api.dependencias import get_crear_reporte
from app.reportes.api.esquemas import ReporteEntrada, ReporteSalida
from app.reportes.application.crear_reporte import CrearReporte, DatosDeReporte
from app.shared.infrastructure.database import get_db

router = APIRouter(prefix="/reportes", tags=["reportes"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=ReporteSalida)
def crear(
    entrada: ReporteEntrada,
    estudiante: Estudiante = Depends(get_estudiante_actual),
    caso_de_uso: CrearReporte = Depends(get_crear_reporte),
    db: Session = Depends(get_db),
):
    """Crea un reporte. El autor sale del token, nunca del cuerpo de la petición."""
    reporte = caso_de_uso.ejecutar(DatosDeReporte(autor_id=estudiante.id, **entrada.model_dump()))
    db.commit()
    return ReporteSalida.desde_dominio(reporte)
