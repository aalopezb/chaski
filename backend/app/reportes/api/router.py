"""Endpoints de Reportes: /reportes/..."""

from uuid import UUID

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.identidad.api.dependencias import get_estudiante_actual
from app.identidad.domain.estudiante import Estudiante
from app.reportes.api.dependencias import (
    get_canal,
    get_consultar_cercanos,
    get_crear_reporte,
    get_marcar_falso,
    get_moderador,
)
from app.reportes.api.esquemas import ReporteCercanoSalida, ReporteEntrada, ReporteSalida
from app.reportes.api.tiempo_real import avisar_reporte, avisar_retiro
from app.reportes.application.consultar_cercanos import ConsultarReportesCercanos
from app.reportes.application.crear_reporte import CrearReporte, DatosDeReporte
from app.reportes.application.marcar_falso import MarcarReporteFalso, ReporteNoEncontrado
from app.reportes.infrastructure.canal_websocket import CanalDeReportes
from app.shared.infrastructure.database import get_db

router = APIRouter(prefix="/reportes", tags=["reportes"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=ReporteSalida)
def crear(
    entrada: ReporteEntrada,
    tareas: BackgroundTasks,
    estudiante: Estudiante = Depends(get_estudiante_actual),
    caso_de_uso: CrearReporte = Depends(get_crear_reporte),
    canal: CanalDeReportes = Depends(get_canal),
    db: Session = Depends(get_db),
):
    """Crea un reporte. El autor sale del token, nunca del cuerpo de la petición."""
    reporte = caso_de_uso.ejecutar(DatosDeReporte(autor_id=estudiante.id, **entrada.model_dump()))
    db.commit()
    # Se avisa después del commit y de responder: si algo falla al guardar, nadie se entera de
    # un reporte que no existe.
    tareas.add_task(avisar_reporte, canal, "reporte_nuevo", reporte)
    return ReporteSalida.desde_dominio(reporte, estudiante.id)


@router.get("/cercanos", response_model=list[ReporteCercanoSalida])
def cercanos(
    latitud: float = Query(ge=-90, le=90, examples=[-0.2001]),
    longitud: float = Query(ge=-180, le=180, examples=[-78.5035]),
    radio_metros: int = Query(default=1000, ge=50, le=5000),
    categoria: str | None = Query(default=None, description="rojo, amarillo, verde o gris"),
    dias: int = Query(default=30, ge=1, le=90, description="Antigüedad máxima"),
    estudiante: Estudiante = Depends(get_estudiante_actual),
    caso_de_uso: ConsultarReportesCercanos = Depends(get_consultar_cercanos),
):
    """Reportes activos alrededor de un punto, del más cercano al más lejano (máximo 200)."""
    encontrados = caso_de_uso.ejecutar(latitud, longitud, radio_metros, categoria, dias)
    return [ReporteCercanoSalida.desde_cercano(c, estudiante.id) for c in encontrados]


@router.post("/{reporte_id}/falso", status_code=status.HTTP_204_NO_CONTENT)
def marcar_falso(
    reporte_id: UUID,
    tareas: BackgroundTasks,
    moderador: Estudiante = Depends(get_moderador),
    caso_de_uso: MarcarReporteFalso = Depends(get_marcar_falso),
    canal: CanalDeReportes = Depends(get_canal),
    db: Session = Depends(get_db),
):
    """Retira del mapa un reporte malintencionado. Solo para los correos de MODERADORES."""
    try:
        caso_de_uso.ejecutar(reporte_id, moderador.id)
    except ReporteNoEncontrado as error:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(error)) from error
    db.commit()
    tareas.add_task(avisar_retiro, canal, reporte_id)
