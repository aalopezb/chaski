"""Movimiento de un rastreador simulado: Python puro, sin MQTT, para poder probarlo."""

import json
import math
import random
from dataclasses import dataclass, field
from datetime import UTC, datetime

METROS_POR_GRADO = 111_320

# Vuelta aproximada por el campus de la UCE (latitud, longitud).
CAMPUS = [
    (-0.1990, -78.5045),
    (-0.1996, -78.5030),
    (-0.2008, -78.5028),
    (-0.2014, -78.5042),
    (-0.2003, -78.5052),
]


@dataclass
class RastreadorSimulado:
    """Camina entre los puntos de la ruta. Con `alejarse`, sigue en línea recta hacia el norte."""

    codigo: str
    ruta: list[tuple[float, float]] = field(default_factory=lambda: list(CAMPUS))
    velocidad: float = 1.4  # metros por segundo, una persona caminando
    alejarse: bool = False
    bateria: float = 100.0
    consumo_por_minuto: float = 0.5
    error_gps_metros: float = 3.0
    azar: random.Random = field(default_factory=random.Random)

    def __post_init__(self) -> None:
        self.latitud, self.longitud = self.ruta[0]
        self._destino = 1 % len(self.ruta)

    def avanzar(self, segundos: float) -> None:
        self.bateria = max(0.0, self.bateria - self.consumo_por_minuto * segundos / 60)
        metros = self.velocidad * segundos
        if self.alejarse:
            self.latitud += metros / METROS_POR_GRADO
            return
        # Puede llegar a más de un punto de la ruta en un solo paso; el límite evita
        # quedarse dando vueltas si la ruta tiene un único punto.
        for _ in range(len(self.ruta) * 10):
            metros = self._caminar_hacia_el_destino(metros)
            if metros <= 0:
                break

    def _caminar_hacia_el_destino(self, metros: float) -> float:
        """Avanza hacia el siguiente punto y devuelve los metros que sobran."""
        latitud, longitud = self.ruta[self._destino]
        norte = (latitud - self.latitud) * METROS_POR_GRADO
        este = (longitud - self.longitud) * METROS_POR_GRADO
        distancia = math.hypot(norte, este)
        if distancia <= metros:
            self.latitud, self.longitud = latitud, longitud
            self._destino = (self._destino + 1) % len(self.ruta)
            return metros - distancia
        self.latitud += (latitud - self.latitud) * metros / distancia
        self.longitud += (longitud - self.longitud) * metros / distancia
        return 0

    @property
    def topico(self) -> str:
        return f"chaski/rastreadores/{self.codigo}/ubicacion"

    def mensaje(self, ahora: datetime | None = None) -> str:
        """JSON igual al que enviará el ESP32, con un pequeño error como el de un GPS real."""
        error = self.error_gps_metros / METROS_POR_GRADO
        return json.dumps(
            {
                "lat": round(self.latitud + self.azar.uniform(-error, error), 6),
                "lon": round(self.longitud + self.azar.uniform(-error, error), 6),
                "bateria": round(self.bateria),
                "fecha": (ahora or datetime.now(UTC)).isoformat(timespec="seconds"),
            }
        )
