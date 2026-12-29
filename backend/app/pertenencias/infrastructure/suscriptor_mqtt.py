"""Adaptador de entrada: recibe por MQTT las ubicaciones de los rastreadores.

Traduce el mensaje del dispositivo al caso de uso. Un mensaje malo se anota y se descarta:
nunca debe detener al suscriptor.
"""

import json
import logging
import re
from collections.abc import Callable
from datetime import datetime

import paho.mqtt.client as mqtt

from app.pertenencias.application.registrar_ubicacion import (
    DatosDeUbicacion,
    RastreadorDesconocido,
)
from app.pertenencias.domain.errores import ErrorDePertenencia

logger = logging.getLogger("chaski.mqtt")

TOPICO = "chaski/rastreadores/+/ubicacion"
_PATRON_TOPICO = re.compile(r"chaski/rastreadores/([^/]+)/ubicacion")


class MensajeInvalido(ValueError):
    pass


def leer_mensaje(topico: str, contenido: bytes) -> DatosDeUbicacion:
    encontrado = _PATRON_TOPICO.fullmatch(topico)
    if encontrado is None:
        raise MensajeInvalido(f"Tópico desconocido: {topico}")
    try:
        datos = json.loads(contenido)
        return DatosDeUbicacion(
            codigo=encontrado.group(1),
            latitud=datos["lat"],
            longitud=datos["lon"],
            bateria=datos["bateria"],
            registrada_en=datetime.fromisoformat(datos["fecha"]),
        )
    except (ValueError, KeyError, TypeError) as error:
        raise MensajeInvalido(f"Mensaje mal formado: {error!r}") from error


class SuscriptorMQTT:
    def __init__(self, registrar: Callable[[DatosDeUbicacion], None]):
        self._registrar = registrar
        self._cliente = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self._cliente.on_connect = self._al_conectar
        self._cliente.on_message = lambda _c, _u, m: self.procesar(m.topic, m.payload)

    def _al_conectar(self, cliente, _userdata, _flags, motivo, _propiedades) -> None:
        if motivo.is_failure:
            logger.error("El broker rechazó la conexión: %s", motivo)
            return
        # Se suscribe aquí para volver a hacerlo cada vez que se reconecta.
        cliente.subscribe(TOPICO, qos=1)
        logger.info("Escuchando %s", TOPICO)

    def procesar(self, topico: str, contenido: bytes) -> None:
        try:
            datos = leer_mensaje(topico, contenido)
            self._registrar(datos)
        except (MensajeInvalido, ErrorDePertenencia, RastreadorDesconocido) as error:
            logger.warning("Mensaje descartado de %s: %s", topico, error)
        except Exception:
            logger.exception("No se pudo guardar la ubicación de %s", topico)
        else:
            logger.info(
                "%s: %.5f, %.5f, batería %s %%",
                datos.codigo,
                datos.latitud,
                datos.longitud,
                datos.bateria,
            )

    def escuchar(self, host: str, puerto: int) -> None:
        """Bloquea el programa y se reconecta solo si se cae el broker."""
        self._cliente.connect(host, puerto)
        self._cliente.loop_forever()

    def detener(self) -> None:
        self._cliente.disconnect()
