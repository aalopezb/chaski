"""Puertos (interfaces) que necesitan los casos de uso de Identidad.

Los casos de uso dependen de estas interfaces, no de argon2, SQLAlchemy o JWT.
Así se pueden probar con implementaciones falsas y cambiar la tecnología sin tocarlos.
"""

from typing import Protocol


class HasherDeSecretos(Protocol):
    """Cifra secretos de forma irreversible (contraseñas y código dactilar)."""

    def hashear(self, secreto: str) -> str: ...

    def verificar(self, secreto: str, hash_guardado: str) -> bool: ...

    def necesita_rehash(self, hash_guardado: str) -> bool: ...
