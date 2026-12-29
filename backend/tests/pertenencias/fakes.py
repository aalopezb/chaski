"""Implementaciones falsas de los puertos de Pertenencias para probar sin base de datos."""

from uuid import UUID

from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Ubicacion


class RepositorioDeRastreadoresEnMemoria:
    def __init__(self):
        self.rastreadores: dict[UUID, Rastreador] = {}
        self.ubicaciones: dict[UUID, list[Ubicacion]] = {}

    def guardar(self, rastreador: Rastreador) -> None:
        self.rastreadores[rastreador.id] = rastreador

    def obtener(self, rastreador_id: UUID) -> Rastreador | None:
        return self.rastreadores.get(rastreador_id)

    def buscar_por_codigo(self, codigo: str) -> Rastreador | None:
        return next((r for r in self.rastreadores.values() if r.codigo == codigo), None)

    def listar_por_dueno(self, dueno_id: UUID) -> list[Rastreador]:
        return [r for r in self.rastreadores.values() if r.dueno_id == dueno_id]

    def agregar_ubicacion(self, rastreador_id: UUID, ubicacion: Ubicacion) -> bool:
        historial = self.ubicaciones.setdefault(rastreador_id, [])
        if any(u.registrada_en == ubicacion.registrada_en for u in historial):
            return False
        historial.append(ubicacion)
        return True

    def historial(self, rastreador_id: UUID, limite: int = 100) -> list[Ubicacion]:
        historial = self.ubicaciones.get(rastreador_id, [])
        return sorted(historial, key=lambda u: u.registrada_en, reverse=True)[:limite]
