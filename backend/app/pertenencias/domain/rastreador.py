"""Entidad Rastreador: dispositivo que va dentro de una pertenencia (mochila, laptop...)."""

import re
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

from app.pertenencias.domain.errores import (
    CodigoDeRastreadorInvalido,
    NombreDePertenenciaInvalido,
)
from app.pertenencias.domain.ubicacion import Ubicacion

# Código impreso en el dispositivo, por ejemplo CHK-0001. También va en el tópico MQTT.
_PATRON_CODIGO = re.compile(r"CHK-\d{4}")
MAX_CARACTERES_NOMBRE = 40
BATERIA_BAJA = 20
TIEMPO_SIN_SENAL = timedelta(minutes=10)


def normalizar_codigo(codigo: str) -> str:
    limpio = (codigo or "").strip().upper()
    if not _PATRON_CODIGO.fullmatch(limpio):
        raise CodigoDeRastreadorInvalido("El código del rastreador tiene el formato CHK-0001")
    return limpio


@dataclass(eq=False, slots=True)
class Rastreador:
    codigo: str
    dueno_id: UUID
    nombre_pertenencia: str
    id: UUID = field(default_factory=uuid4)
    ultima_ubicacion: Ubicacion | None = None

    def __post_init__(self) -> None:
        self.codigo = normalizar_codigo(self.codigo)
        self.nombre_pertenencia = " ".join((self.nombre_pertenencia or "").split())
        if not 1 <= len(self.nombre_pertenencia) <= MAX_CARACTERES_NOMBRE:
            raise NombreDePertenenciaInvalido(
                f"El nombre de la pertenencia debe tener entre 1 y {MAX_CARACTERES_NOMBRE} letras"
            )

    def registrar_ubicacion(self, ubicacion: Ubicacion) -> bool:
        """Actualiza la última ubicación. Devuelve False si llegó un dato más viejo:
        cuando el rastreador recupera la señal puede enviar mensajes atrasados."""
        ultima = self.ultima_ubicacion
        if ultima is not None and ubicacion.registrada_en <= ultima.registrada_en:
            return False
        self.ultima_ubicacion = ubicacion
        return True

    def bateria_baja(self) -> bool:
        return self.ultima_ubicacion is not None and self.ultima_ubicacion.bateria <= BATERIA_BAJA

    def en_linea(self, ahora: datetime | None = None) -> bool:
        """True si envió su ubicación en los últimos 10 minutos."""
        if self.ultima_ubicacion is None:
            return False
        return (ahora or datetime.now(UTC)) - self.ultima_ubicacion.registrada_en < TIEMPO_SIN_SENAL

    def __eq__(self, otro: object) -> bool:
        return isinstance(otro, Rastreador) and otro.id == self.id

    def __hash__(self) -> int:
        return hash(self.id)
