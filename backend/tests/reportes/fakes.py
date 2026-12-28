"""Implementaciones falsas de los puertos de Reportes para probar sin base de datos."""

from uuid import UUID

from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.reporte import Reporte


class RepositorioDeReportesEnMemoria:
    def __init__(self):
        self.reportes: dict[UUID, Reporte] = {}

    def guardar(self, reporte: Reporte) -> None:
        self.reportes[reporte.id] = reporte

    def obtener(self, reporte_id: UUID) -> Reporte | None:
        return self.reportes.get(reporte_id)

    def listar_activos(self, limite: int = 100) -> list[Reporte]:
        activos = [r for r in self.reportes.values() if r.activo]
        return sorted(activos, key=lambda r: r.creado_en, reverse=True)[:limite]

    def buscar_cercanos(
        self, centro: Coordenada, radio_metros, desde, categoria=None, limite=200
    ) -> list[Reporte]:
        encontrados = [
            r
            for r in self.reportes.values()
            if r.activo
            and r.creado_en >= desde
            and categoria in (None, r.categoria)
            and centro.distancia_metros(r.coordenada) <= radio_metros
        ]
        encontrados.sort(key=lambda r: centro.distancia_metros(r.coordenada))
        return encontrados[:limite]
