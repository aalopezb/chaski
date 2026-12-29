"""Simulador de rastreador: publica ubicaciones por MQTT como lo hará el ESP32.

Uso (desde la raíz del repositorio, con el entorno virtual del backend activado):
    python simulador/main.py                                  # CHK-0001, cada 5 segundos
    python simulador/main.py --codigo CHK-0002 --cada 2
    python simulador/main.py --alejarse --velocidad 10        # sale del campus
"""

import argparse
import os
import time

import paho.mqtt.client as mqtt
from recorrido import RastreadorSimulado


def leer_opciones() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Rastreador simulado de Chaski")
    parser.add_argument("--codigo", default="CHK-0001", help="código del rastreador")
    parser.add_argument("--cada", type=float, default=5, help="segundos entre mensajes")
    parser.add_argument("--velocidad", type=float, default=1.4, help="metros por segundo")
    parser.add_argument("--bateria", type=float, default=100, help="batería inicial (0 a 100)")
    parser.add_argument("--alejarse", action="store_true", help="sale del campus en línea recta")
    parser.add_argument("--host", default=os.getenv("MQTT_HOST", "localhost"))
    parser.add_argument("--puerto", type=int, default=int(os.getenv("MQTT_PORT", "1883")))
    return parser.parse_args()


def main() -> None:
    opciones = leer_opciones()
    rastreador = RastreadorSimulado(
        codigo=opciones.codigo,
        velocidad=opciones.velocidad,
        bateria=opciones.bateria,
        alejarse=opciones.alejarse,
    )
    cliente = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    try:
        cliente.connect(opciones.host, opciones.puerto)
    except OSError as error:
        raise SystemExit(
            f"No hay broker MQTT en {opciones.host}:{opciones.puerto} ({error}). "
            "Levántalo con: docker compose up -d mqtt"
        ) from error
    cliente.loop_start()  # la red corre en otro hilo y se reconecta sola

    print(f"Publicando en {rastreador.topico} cada {opciones.cada} s. Ctrl + C para salir.")
    try:
        while rastreador.bateria > 0:
            mensaje = rastreador.mensaje()
            cliente.publish(rastreador.topico, mensaje, qos=1)
            print(mensaje, flush=True)
            time.sleep(opciones.cada)
            rastreador.avanzar(opciones.cada)
        print("El rastreador se quedó sin batería")
    except KeyboardInterrupt:
        print("\nSimulador detenido")
    finally:
        cliente.loop_stop()
        cliente.disconnect()


if __name__ == "__main__":
    main()
