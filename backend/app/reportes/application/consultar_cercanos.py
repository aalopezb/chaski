"""Caso de uso: qué pasa cerca de un punto del mapa."""

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.reporte import Reporte
from app.reportes.domain.repositorio import RepositorioDeReportes

MAX_RESULTADOS = 200


@dataclass(frozen=True)
class ReporteCercano:
    reporte: Reporte
    distancia_metros: float


class ConsultarReportesCercanos:
    def __init__(self, repositorio: RepositorioDeReportes):
        self._repositorio = repositorio

    def ejecutar(
        self,
        latitud: float,
        longitud: float,
        radio_metros: int = 1000,
        categoria: str | None = None,
        dias: int = 30,
    ) -> list[ReporteCercano]:
        """Reportes activos dentro del radio, del más cercano al más lejano."""
        centro = Coordenada(latitud, longitud)
        reportes = self._repositorio.buscar_cercanos(
            centro=centro,
            radio_metros=radio_metros,
            desde=datetime.now(UTC) - timedelta(days=dias),
            categoria=Categoria.desde_texto(categoria) if categoria else None,
            limite=MAX_RESULTADOS,
        )
        return [
            ReporteCercano(reporte, round(centro.distancia_metros(reporte.coordenada), 1))
            for reporte in reportes
        ]
