"""Value objects de Identidad: se validan al crearse y no cambian nunca."""

import re
from dataclasses import dataclass

from app.identidad.domain.errores import (
    CodigoDactilarInvalido,
    ContrasenaInsegura,
    CorreoInvalido,
    NombreInvalido,
)

DOMINIO_INSTITUCIONAL = "uce.edu.ec"
_PATRON_CORREO = re.compile(r"^[a-z0-9._%+-]+@uce\.edu\.ec$")
# Los 6 primeros caracteres del código dactilar: letra, 4 dígitos, letra (ej. V4343V).
_PATRON_CODIGO_DACTILAR = re.compile(r"^[A-Z]\d{4}[A-Z]$")
_PATRON_NOMBRE = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ' -]{2,50}$")
MIN_CARACTERES_CONTRASENA = 8


@dataclass(frozen=True, slots=True)
class CorreoInstitucional:
    valor: str

    def __post_init__(self) -> None:
        normalizado = (self.valor or "").strip().lower()
        if not _PATRON_CORREO.match(normalizado):
            raise CorreoInvalido(f"El correo debe ser institucional (@{DOMINIO_INSTITUCIONAL})")
        object.__setattr__(self, "valor", normalizado)

    @property
    def usuario(self) -> str:
        """Parte antes de la @, por ejemplo 'aalopezb'."""
        return self.valor.split("@")[0]

    def __str__(self) -> str:
        return self.valor


@dataclass(frozen=True, slots=True)
class CodigoDactilar:
    """Los 6 primeros caracteres del código dactilar de la cédula.

    Nunca se guarda en texto plano: el caso de uso lo cifra con argon2 antes de persistir.
    """

    valor: str

    def __post_init__(self) -> None:
        normalizado = (self.valor or "").strip().upper().replace(" ", "")
        if not _PATRON_CODIGO_DACTILAR.match(normalizado):
            raise CodigoDactilarInvalido(
                "El código dactilar son los 6 primeros caracteres: letra, 4 números y letra"
            )
        object.__setattr__(self, "valor", normalizado)

    def __repr__(self) -> str:
        # Evita que el código aparezca completo en logs o mensajes de error.
        return f"CodigoDactilar('{self.valor[0]}****{self.valor[-1]}')"


@dataclass(frozen=True, slots=True)
class Contrasena:
    """Contraseña en texto plano, solo mientras se valida y se cifra."""

    valor: str

    def __post_init__(self) -> None:
        if len(self.valor or "") < MIN_CARACTERES_CONTRASENA:
            raise ContrasenaInsegura(
                f"La contraseña debe tener al menos {MIN_CARACTERES_CONTRASENA} caracteres"
            )
        if not re.search(r"[A-Za-z]", self.valor) or not re.search(r"\d", self.valor):
            raise ContrasenaInsegura("La contraseña debe tener letras y números")

    def __repr__(self) -> str:
        return "Contrasena('********')"


@dataclass(frozen=True, slots=True)
class NombrePersona:
    valor: str

    def __post_init__(self) -> None:
        limpio = " ".join((self.valor or "").split())
        if not _PATRON_NOMBRE.match(limpio):
            raise NombreInvalido("El nombre y el apellido solo pueden tener letras (2 a 50)")
        object.__setattr__(self, "valor", limpio.title())

    def __str__(self) -> str:
        return self.valor
