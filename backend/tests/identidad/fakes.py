"""Implementaciones falsas de los puertos para probar casos de uso sin base de datos."""

from uuid import UUID

from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.value_objects import CorreoInstitucional


class RepositorioEnMemoria:
    def __init__(self):
        self.estudiantes: dict[UUID, Estudiante] = {}

    def guardar(self, estudiante: Estudiante) -> None:
        self.estudiantes[estudiante.id] = estudiante

    def obtener(self, estudiante_id: UUID) -> Estudiante | None:
        return self.estudiantes.get(estudiante_id)

    def buscar_por_correo(self, correo: CorreoInstitucional) -> Estudiante | None:
        return next((e for e in self.estudiantes.values() if e.correo == correo), None)

    def existe_correo(self, correo: CorreoInstitucional) -> bool:
        return self.buscar_por_correo(correo) is not None


class HasherFalso:
    """Hash reversible y predecible: solo para pruebas."""

    def hashear(self, secreto: str) -> str:
        return f"hash:{secreto}"

    def verificar(self, secreto: str, hash_guardado: str) -> bool:
        return hash_guardado == f"hash:{secreto}"

    def necesita_rehash(self, hash_guardado: str) -> bool:
        return False


class TokensFalsos:
    def crear(self, estudiante_id: UUID, correo: str) -> str:
        return f"token:{estudiante_id}"

    def leer(self, token: str) -> UUID:
        from app.identidad.application.errores import TokenInvalido

        if not token.startswith("token:"):
            raise TokenInvalido()
        return UUID(token.removeprefix("token:"))


class RepositorioDeCodigosEnMemoria:
    def __init__(self):
        self.codigos = {}

    def guardar(self, codigo) -> None:
        self.codigos[codigo.estudiante_id] = codigo

    def obtener(self, estudiante_id: UUID):
        return self.codigos.get(estudiante_id)

    def eliminar(self, estudiante_id: UUID) -> None:
        self.codigos.pop(estudiante_id, None)


class NotificadorFalso:
    """Guarda el último código enviado a cada correo para usarlo en las pruebas."""

    def __init__(self):
        self.enviados: dict[str, str] = {}

    def enviar(self, correo: str, nombre: str, codigo: str) -> None:
        self.enviados[correo] = codigo
