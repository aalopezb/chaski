"""Carga 30 reportes de prueba alrededor de la UCE (Av. América, La Gasca, Miraflores).

Uso (desde backend/, con la base levantada y migrada):
    python -m scripts.seed_reportes            # borra los de prueba anteriores y crea 30
    python -m scripts.seed_reportes --limpiar  # solo borra los de prueba

Todos los reportes de prueba tienen el mismo autor_id (AUTOR_SEED), así se pueden borrar
sin tocar los reportes reales. Las coordenadas son aproximadas: ajústenlas con Google Maps.
"""

import argparse
import math
import random
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import UUID

from sqlalchemy import delete

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.reporte import Reporte
from app.reportes.infrastructure.modelos import ReporteModelo
from app.reportes.infrastructure.repositorio_sqlalchemy import RepositorioDeReportesSQLAlchemy
from app.shared.infrastructure.database import SessionLocal

AUTOR_SEED = UUID("00000000-0000-0000-0000-00000000c4a5")
SEMILLA = 2026  # misma semilla = mismos datos en todas las compus


@dataclass(frozen=True)
class Zona:
    nombre: str
    centro: Coordenada
    radio_metros: int


ZONAS = [
    Zona("Campus UCE", Coordenada(-0.2000, -78.5040), 350),
    Zona("Av. América", Coordenada(-0.2010, -78.5000), 300),
    Zona("La Gasca", Coordenada(-0.1975, -78.5085), 300),
    Zona("Miraflores", Coordenada(-0.2065, -78.5070), 300),
]

# Cuántos reportes de cada color (suman 30)
CANTIDADES = {
    Categoria.ROJO: 12,
    Categoria.AMARILLO: 9,
    Categoria.VERDE: 5,
    Categoria.GRIS: 4,
}

DESCRIPCIONES = {
    Categoria.ROJO: [
        "Robo de celular en la parada del bus",
        "Asalto a estudiante con arma blanca",
        "Intento de robo de mochila",
        "Acoso verbal a una estudiante",
        "Amenazas a estudiantes a la salida de clases",
        "Arranchador en moto",
        "Robo de laptop dentro del bus",
    ],
    Categoria.AMARILLO: [
        "Poca iluminación en la vereda",
        "Persona sospechosa merodeando",
        "Congestión vehicular fuerte",
        "Calle sola después de las 19:00",
        "Lámpara del parque dañada",
    ],
    Categoria.VERDE: [
        "Garita de seguridad UCE",
        "UPC de la Policía Nacional",
        "Punto de auxilio con guardia",
        "Presencia policial constante",
    ],
    Categoria.GRIS: [
        "Feria estudiantil en el ágora",
        "Corte de luz programado",
        "Marcha estudiantil en la avenida",
        "Obras en la vereda",
    ],
}

METROS_POR_GRADO = 111_320


def punto_aleatorio(zona: Zona, rng: random.Random) -> Coordenada:
    """Punto al azar dentro de un círculo alrededor del centro de la zona."""
    distancia = zona.radio_metros * rng.random() ** 0.5
    angulo = rng.uniform(0, 360)
    delta_lat = distancia * math.cos(math.radians(angulo)) / METROS_POR_GRADO
    delta_lon = distancia * math.sin(math.radians(angulo)) / METROS_POR_GRADO
    return Coordenada(
        round(zona.centro.latitud + delta_lat, 6), round(zona.centro.longitud + delta_lon, 6)
    )


def generar_reportes(semilla: int = SEMILLA) -> list[Reporte]:
    rng = random.Random(semilla)
    ahora = datetime.now(UTC)
    reportes = []
    for categoria, cantidad in CANTIDADES.items():
        for _ in range(cantidad):
            zona = rng.choice(ZONAS)
            reporte = Reporte(
                autor_id=AUTOR_SEED,
                categoria=categoria,
                coordenada=punto_aleatorio(zona, rng),
                descripcion=f"{rng.choice(DESCRIPCIONES[categoria])} ({zona.nombre})",
                creado_en=ahora - timedelta(minutes=rng.randint(5, 7 * 24 * 60)),
            )
            reportes.append(reporte)
    return reportes


def limpiar(sesion) -> int:
    resultado = sesion.execute(delete(ReporteModelo).where(ReporteModelo.autor_id == AUTOR_SEED))
    return resultado.rowcount


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limpiar", action="store_true", help="solo borra los datos de prueba")
    args = parser.parse_args()

    with SessionLocal() as sesion:
        borrados = limpiar(sesion)
        print(f"Borrados {borrados} reportes de prueba anteriores")
        if not args.limpiar:
            repositorio = RepositorioDeReportesSQLAlchemy(sesion)
            reportes = generar_reportes()
            for reporte in reportes:
                repositorio.guardar(reporte)
            resumen = ", ".join(f"{c.value}: {n}" for c, n in CANTIDADES.items())
            print(f"Creados {len(reportes)} reportes ({resumen})")
        sesion.commit()


if __name__ == "__main__":
    main()
