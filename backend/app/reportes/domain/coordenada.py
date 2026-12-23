"""Value object Coordenada: un punto en el mapa (WGS 84, SRID 4326)."""

import math
from dataclasses import dataclass

from app.reportes.domain.errores import CoordenadaInvalida

RADIO_TIERRA_METROS = 6_371_000


@dataclass(frozen=True, slots=True)
class Coordenada:
    latitud: float
    longitud: float

    def __post_init__(self) -> None:
        if not isinstance(self.latitud, int | float) or not isinstance(self.longitud, int | float):
            raise CoordenadaInvalida("La latitud y la longitud deben ser números")
        if not -90 <= self.latitud <= 90:
            raise CoordenadaInvalida(f"Latitud fuera de rango: {self.latitud}")
        if not -180 <= self.longitud <= 180:
            raise CoordenadaInvalida(f"Longitud fuera de rango: {self.longitud}")

    def distancia_metros(self, otra: "Coordenada") -> float:
        """Distancia aproximada con la fórmula de Haversine."""
        lat1, lat2 = math.radians(self.latitud), math.radians(otra.latitud)
        delta_lat = lat2 - lat1
        delta_lon = math.radians(otra.longitud - self.longitud)
        a = (
            math.sin(delta_lat / 2) ** 2
            + math.cos(lat1) * math.cos(lat2) * math.sin(delta_lon / 2) ** 2
        )
        return 2 * RADIO_TIERRA_METROS * math.asin(math.sqrt(a))

    def como_wkt(self) -> str:
        """Texto WKT que entiende PostGIS. Ojo: el orden es longitud, latitud."""
        return f"POINT({self.longitud} {self.latitud})"
