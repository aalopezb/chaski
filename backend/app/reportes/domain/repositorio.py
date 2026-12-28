"""Puerto del repositorio de reportes. La implementación vive en infrastructure/."""

from datetime import datetime
from typing import Protocol
from uuid import UUID

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.reporte import Reporte


class RepositorioDeReportes(Protocol):
    def guardar(self, reporte: Reporte) -> None: ...

    def obtener(self, reporte_id: UUID) -> Reporte | None: ...

    def listar_activos(self, limite: int = 100) -> list[Reporte]: ...

    def buscar_cercanos(
        self,
        centro: Coordenada,
        radio_metros: int,
        desde: datetime,
        categoria: Categoria | None = None,
        limite: int = 200,
    ) -> list[Reporte]:
        """Reportes activos creados después de `desde`, del más cercano al más lejano."""
        ...
