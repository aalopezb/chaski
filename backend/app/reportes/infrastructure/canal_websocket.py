"""Canal en memoria: reparte los eventos de reportes a los celulares conectados.

Funciona con un solo proceso de uvicorn, que es lo que usamos. Con varios procesos haría falta
un intermediario (por ejemplo LISTEN/NOTIFY de PostgreSQL o Redis).
"""

import asyncio
import logging
from collections.abc import Callable
from uuid import UUID

from fastapi import WebSocket

logger = logging.getLogger("chaski.tiempo_real")
SEGUNDOS_POR_ENVIO = 5


class CanalDeReportes:
    def __init__(self):
        self._conexiones: dict[WebSocket, UUID] = {}

    def __len__(self) -> int:
        return len(self._conexiones)

    def conectar(self, conexion: WebSocket, estudiante_id: UUID) -> None:
        self._conexiones[conexion] = estudiante_id

    def desconectar(self, conexion: WebSocket) -> None:
        self._conexiones.pop(conexion, None)

    async def difundir(self, crear_mensaje: Callable[[UUID], dict]) -> None:
        """Envía a cada estudiante el mensaje que `crear_mensaje` arma para él."""
        # Se copia la lista porque alguien puede conectarse o irse mientras se envía.
        conexiones = list(self._conexiones.items())
        await asyncio.gather(
            *(self._enviar(conexion, crear_mensaje(quien)) for conexion, quien in conexiones)
        )

    async def _enviar(self, conexion: WebSocket, mensaje: dict) -> None:
        try:
            # El límite evita que un celular sin señal retrase a los demás.
            await asyncio.wait_for(conexion.send_json(mensaje), SEGUNDOS_POR_ENVIO)
        except Exception:
            logger.info("Se quitó una conexión que ya no responde")
            self.desconectar(conexion)
