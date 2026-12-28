"""Caso de uso: un estudiante crea un reporte manual en un punto del mapa."""

from dataclasses import dataclass
from uuid import UUID

from app.reportes.domain.reporte import Reporte
from app.reportes.domain.repositorio import RepositorioDeReportes


@dataclass(frozen=True)
class DatosDeReporte:
    autor_id: UUID
    categoria: str
    latitud: float
    longitud: float
    descripcion: str | None = None


class CrearReporte:
    def __init__(self, repositorio: RepositorioDeReportes):
        self._repositorio = repositorio

    def ejecutar(self, datos: DatosDeReporte) -> Reporte:
        # Reporte.crear valida la categoría, la coordenada y la descripción.
        reporte = Reporte.crear(
            autor_id=datos.autor_id,
            categoria=datos.categoria,
            latitud=datos.latitud,
            longitud=datos.longitud,
            descripcion=datos.descripcion,
        )
        self._repositorio.guardar(reporte)
        return reporte
