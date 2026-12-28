"""Implementaciones falsas de los puertos de Reportes para probar sin base de datos."""

from uuid import UUID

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
