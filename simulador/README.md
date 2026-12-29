# Simulador de rastreador

Programa en Python que se hace pasar por el rastreador GPS hasta que llegue el ESP32 (sprint 5).
Camina por el campus de la UCE y publica su ubicación por MQTT.

## Ejecutar

Desde la raíz del repositorio, con el entorno virtual del backend activado:

```bash
pip install -r backend/requirements.txt
docker compose up -d mqtt
python simulador/main.py
```

| Opción | Para qué sirve | Por defecto |
|---|---|---|
| `--codigo` | Código del rastreador | `CHK-0001` |
| `--cada` | Segundos entre mensajes | `5` |
| `--velocidad` | Metros por segundo | `1.4` (caminando) |
| `--bateria` | Batería inicial | `100` |
| `--alejarse` | Sale del campus en línea recta | no |

## Ver los mensajes

```bash
docker exec chaski-mqtt mosquitto_sub -t "chaski/#" -v
```

## Guardar las ubicaciones en la base

Los comandos van dentro de `backend/`, con la base migrada y una cuenta ya registrada.

1. Asigna el rastreador a tu cuenta (solo la primera vez):

```bash
python -m scripts.crear_rastreador --correo tu-usuario@uce.edu.ec --nombre "Mochila"
```

2. En una terminal, deja escuchando al suscriptor:

```bash
python -m scripts.escuchar_rastreadores
```

3. En otra terminal, desde la raíz, corre `python simulador/main.py`. En la primera debe aparecer
   una línea por cada ubicación guardada.

4. Con la API corriendo y tu sesión autorizada en http://localhost:8000/docs, prueba
   `GET /pertenencias/rastreadores`: debe salir tu mochila con su última ubicación.

## Contrato con el ESP32

- Tópico: `chaski/rastreadores/<código>/ubicacion`
- Calidad de servicio: QoS 1 (el mensaje llega al menos una vez)
- Mensaje en JSON, con la fecha en UTC:

```json
{"lat": -0.199, "lon": -78.5045, "bateria": 87, "fecha": "2027-01-05T12:00:00+00:00"}
```

El ESP32 debe publicar exactamente lo mismo. Así se cambia el simulador por el dispositivo real
sin tocar el backend.

## Pruebas

```bash
cd simulador
pytest
```
