"""Puertos (interfaces) que necesitan los casos de uso de Identidad.

Los casos de uso dependen de estas interfaces, no de argon2, SQLAlchemy o JWT.
Así se pueden probar con implementaciones falsas y cambiar la tecnología sin tocarlos.
"""

from typing import Protocol
from uuid import UUID


class HasherDeSecretos(Protocol):
    """Cifra secretos de forma irreversible (contraseñas y código dactilar)."""

    def hashear(self, secreto: str) -> str: ...

    def verificar(self, secreto: str, hash_guardado: str) -> bool: ...

    def necesita_rehash(self, hash_guardado: str) -> bool: ...


class GeneradorDeTokens(Protocol):
    """Crea y lee los tokens de sesión (JWT)."""

    def crear(self, estudiante_id: UUID, correo: str) -> str: ...

    def leer(self, token: str) -> UUID:
        """Devuelve el id del estudiante o lanza TokenInvalido."""
        ...


class NotificadorDeCodigos(Protocol):
    """Hace llegar el código de verificación al estudiante (correo, consola...)."""

    def enviar(self, correo: str, nombre: str, codigo: str) -> None: ...
