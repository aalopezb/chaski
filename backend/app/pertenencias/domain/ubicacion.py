"""Value objects Punto y Ubicacion: dónde y cuándo estuvo un rastreador."""

import math
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from app.pertenencias.domain.errores import PuntoInvalido, UbicacionInvalida

RADIO_TIERRA_METROS = 6_371_000
# El reloj del rastreador puede ir un poco adelantado respecto al servidor.
TOLERANCIA_DEL_RELOJ = timedelta(minutes=5)


@dataclass(frozen=True, slots=True)
class Punto:
    """Se parece a Coordenada de Reportes, pero cada contexto tiene sus propias clases:
    así un cambio en el mapa no rompe el rastreo."""

    latitud: float
    longitud: float

    def __post_init__(self) -> None:
        if not isinstance(self.latitud, int | float) or not isinstance(self.longitud, int | float):
            raise PuntoInvalido("La latitud y la longitud deben ser números")
        if not -90 <= self.latitud <= 90:
            raise PuntoInvalido(f"Latitud fuera de rango: {self.latitud}")
        if not -180 <= self.longitud <= 180:
            raise PuntoInvalido(f"Longitud fuera de rango: {self.longitud}")

    def distancia_metros(self, otro: "Punto") -> float:
        """Distancia aproximada con la fórmula de Haversine."""
        lat1, lat2 = math.radians(self.latitud), math.radians(otro.latitud)
        delta_lat = lat2 - lat1
        delta_lon = math.radians(otro.longitud - self.longitud)
        a = (
            math.sin(delta_lat / 2) ** 2
            + math.cos(lat1) * math.cos(lat2) * math.sin(delta_lon / 2) ** 2
        )
        return 2 * RADIO_TIERRA_METROS * math.asin(math.sqrt(a))

    def como_wkt(self) -> str:
        """Texto WKT que entiende PostGIS. Ojo: el orden es longitud, latitud."""
        return f"POINT({self.longitud} {self.latitud})"


@dataclass(frozen=True, slots=True)
class Ubicacion:
    punto: Punto
    bateria: int  # porcentaje de 0 a 100
    registrada_en: datetime  # hora que marca el rastreador, no la de llegada

    def __post_init__(self) -> None:
        if not isinstance(self.bateria, int) or not 0 <= self.bateria <= 100:
            raise UbicacionInvalida(f"La batería debe estar entre 0 y 100: {self.bateria}")
        if self.registrada_en.tzinfo is None:
            raise UbicacionInvalida("La fecha de la ubicación debe tener zona horaria")
        if self.registrada_en > datetime.now(UTC) + TOLERANCIA_DEL_RELOJ:
            raise UbicacionInvalida("La ubicación tiene una fecha futura")
