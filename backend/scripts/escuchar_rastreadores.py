"""Guarda en la base las ubicaciones que llegan por MQTT.

Es un programa aparte de la API: si uno se cae, el otro sigue. Uso (desde backend/):
    python -m scripts.escuchar_rastreadores
"""

import logging

from app.config import get_settings
from app.pertenencias.application.registrar_ubicacion import DatosDeUbicacion, RegistrarUbicacion
from app.pertenencias.infrastructure.repositorio_sqlalchemy import (
    RepositorioDeRastreadoresSQLAlchemy,
)
from app.pertenencias.infrastructure.suscriptor_mqtt import SuscriptorMQTT
from app.shared.infrastructure.database import SessionLocal


def registrar(datos: DatosDeUbicacion) -> None:
    """Una sesión corta por mensaje, igual que la API abre una por petición."""
    with SessionLocal.begin() as sesion:
        RegistrarUbicacion(RepositorioDeRastreadoresSQLAlchemy(sesion)).ejecutar(datos)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", datefmt="%H:%M:%S")
    ajustes = get_settings()
    suscriptor = SuscriptorMQTT(registrar)
    try:
        suscriptor.escuchar(ajustes.mqtt_host, ajustes.mqtt_port)
    except OSError as error:
        raise SystemExit(
            f"No hay broker MQTT en {ajustes.mqtt_host}:{ajustes.mqtt_port} ({error}). "
            "Levántalo con: docker compose up -d mqtt"
        ) from error
    except KeyboardInterrupt:
        suscriptor.detener()


if __name__ == "__main__":
    main()
