"""Caso de uso: moderación retira un reporte falso del mapa."""

from uuid import UUID

from app.reportes.domain.reporte import Reporte
from app.reportes.domain.repositorio import RepositorioDeReportes


class ReporteNoEncontrado(Exception):
    def __init__(self):
        super().__init__("El reporte no existe")


class MarcarReporteFalso:
    def __init__(self, repositorio: RepositorioDeReportes):
        self._repositorio = repositorio

    def ejecutar(self, reporte_id: UUID, moderador_id: UUID) -> Reporte:
        reporte = self._repositorio.obtener(reporte_id)
        if reporte is None:
            raise ReporteNoEncontrado()
        reporte.marcar_como_falso(moderador_id)
        self._repositorio.guardar(reporte)
        return reporte
