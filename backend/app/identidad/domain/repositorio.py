"""Puerto del repositorio de estudiantes. La implementación vive en infrastructure/."""

from typing import Protocol
from uuid import UUID

from app.identidad.domain.codigo_verificacion import CodigoVerificacion
from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.value_objects import CorreoInstitucional


class RepositorioDeEstudiantes(Protocol):
    def guardar(self, estudiante: Estudiante) -> None: ...

    def obtener(self, estudiante_id: UUID) -> Estudiante | None: ...

    def buscar_por_correo(self, correo: CorreoInstitucional) -> Estudiante | None: ...

    def existe_correo(self, correo: CorreoInstitucional) -> bool: ...


class RepositorioDeCodigos(Protocol):
    """Guarda un código vigente por estudiante (el nuevo reemplaza al anterior)."""

    def guardar(self, codigo: CodigoVerificacion) -> None: ...

    def obtener(self, estudiante_id: UUID) -> CodigoVerificacion | None: ...

    def eliminar(self, estudiante_id: UUID) -> None: ...
