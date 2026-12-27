"""Código de 6 dígitos que se envía al correo para confirmar la cuenta."""

import secrets
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from uuid import UUID

MINUTOS_VIGENCIA = 15
MAX_INTENTOS = 5


def generar_codigo() -> str:
    """Número aleatorio de 6 dígitos (con ceros a la izquierda), seguro para criptografía."""
    return f"{secrets.randbelow(1_000_000):06d}"


@dataclass(slots=True)
class CodigoVerificacion:
    estudiante_id: UUID
    hash_codigo: str
    expira_en: datetime = field(
        default_factory=lambda: datetime.now(UTC) + timedelta(minutes=MINUTOS_VIGENCIA)
    )
    intentos_fallidos: int = 0

    def expirado(self, ahora: datetime | None = None) -> bool:
        return (ahora or datetime.now(UTC)) >= self.expira_en

    def bloqueado(self) -> bool:
        return self.intentos_fallidos >= MAX_INTENTOS

    def registrar_intento_fallido(self) -> None:
        self.intentos_fallidos += 1

    @property
    def intentos_restantes(self) -> int:
        return max(MAX_INTENTOS - self.intentos_fallidos, 0)
