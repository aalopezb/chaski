"""Puerto del repositorio de estudiantes. La implementación vive en infrastructure/."""

from typing import Protocol
from uuid import UUID

from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.value_objects import CorreoInstitucional


class RepositorioDeEstudiantes(Protocol):
    def guardar(self, estudiante: Estudiante) -> None: ...

    def obtener(self, estudiante_id: UUID) -> Estudiante | None: ...

    def buscar_por_correo(self, correo: CorreoInstitucional) -> Estudiante | None: ...

    def existe_correo(self, correo: CorreoInstitucional) -> bool: ...
