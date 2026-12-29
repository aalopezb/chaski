"""Value object Geocerca: zona circular segura alrededor de un punto."""

from dataclasses import dataclass

from app.pertenencias.domain.errores import RadioInvalido
from app.pertenencias.domain.ubicacion import Punto

# Con menos de 30 metros, el error normal del GPS daría falsas alarmas.
RADIO_MINIMO_METROS = 30
RADIO_MAXIMO_METROS = 5000


@dataclass(frozen=True, slots=True)
class Geocerca:
    centro: Punto
    radio_metros: int

    def __post_init__(self) -> None:
        if not RADIO_MINIMO_METROS <= self.radio_metros <= RADIO_MAXIMO_METROS:
            raise RadioInvalido(
                f"El radio debe estar entre {RADIO_MINIMO_METROS} y {RADIO_MAXIMO_METROS} metros"
            )

    def contiene(self, punto: Punto) -> bool:
        return self.centro.distancia_metros(punto) <= self.radio_metros
