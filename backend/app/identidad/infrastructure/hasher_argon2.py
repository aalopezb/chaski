"""Adaptador del puerto HasherDeSecretos con argon2id."""

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError


class HasherArgon2:
    """Cifra contraseñas y el código dactilar con argon2id.

    Cada hash lleva su propia sal aleatoria, así que el mismo secreto produce
    hashes distintos y no se pueden comparar entre usuarios.
    """

    def __init__(self, hasher: PasswordHasher | None = None):
        # Parámetros recomendados por argon2-cffi (RFC 9106, perfil de bajo consumo de memoria).
        self._hasher = hasher or PasswordHasher()

    def hashear(self, secreto: str) -> str:
        if not secreto:
            raise ValueError("No se puede cifrar un secreto vacío")
        return self._hasher.hash(secreto)

    def verificar(self, secreto: str, hash_guardado: str) -> bool:
        try:
            return self._hasher.verify(hash_guardado, secreto)
        except (VerifyMismatchError, VerificationError, InvalidHashError):
            return False

    def necesita_rehash(self, hash_guardado: str) -> bool:
        """True si el hash se creó con parámetros más débiles que los actuales."""
        return self._hasher.check_needs_rehash(hash_guardado)
