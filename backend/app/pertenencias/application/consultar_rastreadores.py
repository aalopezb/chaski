"""Casos de uso de consulta: mis rastreadores y por dónde han pasado."""

from uuid import UUID

from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.repositorio import RepositorioDeRastreadores
from app.pertenencias.domain.ubicacion import Ubicacion


class RastreadorNoEncontrado(Exception):
    def __init__(self):
        super().__init__("No tienes un rastreador con ese identificador")


class ListarMisRastreadores:
    def __init__(self, repositorio: RepositorioDeRastreadores):
        self._repositorio = repositorio

    def ejecutar(self, dueno_id: UUID) -> list[Rastreador]:
        return self._repositorio.listar_por_dueno(dueno_id)


class ConsultarHistorial:
    def __init__(self, repositorio: RepositorioDeRastreadores):
        self._repositorio = repositorio

    def ejecutar(self, dueno_id: UUID, rastreador_id: UUID, limite: int) -> list[Ubicacion]:
        rastreador = self._repositorio.obtener(rastreador_id)
        # El mismo error si no existe o si es de otra persona: nadie puede averiguar
        # qué rastreadores hay ni dónde están.
        if rastreador is None or rastreador.dueno_id != dueno_id:
            raise RastreadorNoEncontrado()
        return self._repositorio.historial(rastreador_id, limite)
