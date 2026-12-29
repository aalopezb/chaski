"""Puerto del repositorio de rastreadores. La implementación vive en infrastructure/."""

from typing import Protocol
from uuid import UUID

from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Ubicacion


class RepositorioDeRastreadores(Protocol):
    def guardar(self, rastreador: Rastreador) -> None: ...

    def obtener(self, rastreador_id: UUID) -> Rastreador | None: ...

    def buscar_por_codigo(self, codigo: str) -> Rastreador | None: ...

    def listar_por_dueno(self, dueno_id: UUID) -> list[Rastreador]: ...

    def agregar_ubicacion(self, rastreador_id: UUID, ubicacion: Ubicacion) -> bool:
        """Guarda la ubicación en el historial. Devuelve False si ya estaba:
        con QoS 1, MQTT puede entregar el mismo mensaje dos veces."""
        ...

    def historial(self, rastreador_id: UUID, limite: int = 100) -> list[Ubicacion]:
        """Ubicaciones de la más reciente a la más antigua."""
        ...
