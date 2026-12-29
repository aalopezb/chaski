"""Endpoints de Pertenencias: /pertenencias/...

En el sprint 4 quedarán solo para cuentas Premium (tarea 4.3).
"""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.identidad.api.dependencias import get_estudiante_actual
from app.identidad.domain.estudiante import Estudiante
from app.pertenencias.api.dependencias import get_consultar_historial, get_listar_rastreadores
from app.pertenencias.api.esquemas import RastreadorSalida, UbicacionSalida
from app.pertenencias.application.consultar_rastreadores import (
    ConsultarHistorial,
    ListarMisRastreadores,
    RastreadorNoEncontrado,
)

router = APIRouter(prefix="/pertenencias", tags=["pertenencias"])


@router.get("/rastreadores", response_model=list[RastreadorSalida])
def mis_rastreadores(
    estudiante: Estudiante = Depends(get_estudiante_actual),
    caso_de_uso: ListarMisRastreadores = Depends(get_listar_rastreadores),
):
    """Rastreadores del estudiante con su última ubicación, batería y si están en línea."""
    return [RastreadorSalida.desde_dominio(r) for r in caso_de_uso.ejecutar(estudiante.id)]


@router.get("/rastreadores/{rastreador_id}/ubicaciones", response_model=list[UbicacionSalida])
def historial(
    rastreador_id: UUID,
    limite: int = Query(default=100, ge=1, le=500),
    estudiante: Estudiante = Depends(get_estudiante_actual),
    caso_de_uso: ConsultarHistorial = Depends(get_consultar_historial),
):
    """Por dónde pasó el rastreador, de la ubicación más reciente a la más antigua."""
    try:
        ubicaciones = caso_de_uso.ejecutar(estudiante.id, rastreador_id, limite)
    except RastreadorNoEncontrado as error:
        raise HTTPException(status.HTTP_404_NOT_FOUND, str(error)) from error
    return [UbicacionSalida.desde_dominio(u) for u in ubicaciones]
