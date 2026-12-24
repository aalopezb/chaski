"""Puerto del repositorio de reportes. La implementación vive en infrastructure/."""

from typing import Protocol
from uuid import UUID

from app.reportes.domain.reporte import Reporte


class RepositorioDeReportes(Protocol):
    def guardar(self, reporte: Reporte) -> None: ...

    def obtener(self, reporte_id: UUID) -> Reporte | None: ...

    def listar_activos(self, limite: int = 100) -> list[Reporte]: ...
