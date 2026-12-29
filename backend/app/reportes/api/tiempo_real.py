"""WebSocket /ws/reportes: el servidor avisa a la app sin que ella pregunte.

1. La app abre la conexión y envía {"token": "<access_token>"} como primer mensaje.
   El token no va en la URL porque las URL quedan escritas en los registros del servidor.
2. El servidor responde {"tipo": "conectado"} o cierra con el código 4401.
3. Después llegan eventos:
   {"tipo": "reporte_nuevo", "reporte": {...}}
   {"tipo": "reporte_retirado", "id": "..."}
"""

import asyncio
from uuid import UUID

from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from starlette.concurrency import run_in_threadpool

from app.identidad.api.dependencias import get_tokens
from app.identidad.application.errores import TokenInvalido
from app.reportes.api.dependencias import get_canal
from app.reportes.api.esquemas import ReporteSalida
from app.reportes.domain.reporte import Reporte
from app.reportes.infrastructure.canal_websocket import CanalDeReportes

router = APIRouter()

SEGUNDOS_PARA_IDENTIFICARSE = 10
SESION_INVALIDA = 4401


async def avisar_reporte(canal: CanalDeReportes, tipo: str, reporte: Reporte) -> None:
    def para(quien: UUID) -> dict:
        datos = ReporteSalida.desde_dominio(reporte, lector_id=quien)
        return {"tipo": tipo, "reporte": datos.model_dump(mode="json")}

    await canal.difundir(para)


async def avisar_retiro(canal: CanalDeReportes, reporte_id: UUID) -> None:
    await canal.difundir(lambda _quien: {"tipo": "reporte_retirado", "id": str(reporte_id)})


@router.websocket("/ws/reportes")
async def reportes_en_vivo(
    conexion: WebSocket,
    tokens=Depends(get_tokens),
    canal: CanalDeReportes = Depends(get_canal),
):
    await conexion.accept()
    try:
        saludo = await asyncio.wait_for(conexion.receive_json(), SEGUNDOS_PARA_IDENTIFICARSE)
        estudiante_id = await run_in_threadpool(tokens.leer, str(saludo["token"]))
    except WebSocketDisconnect:
        return
    except (TokenInvalido, TimeoutError, ValueError, KeyError, TypeError):
        await conexion.close(code=SESION_INVALIDA, reason="Inicia sesión para continuar")
        return

    canal.conectar(conexion, estudiante_id)
    try:
        await conexion.send_json({"tipo": "conectado"})
        while True:
            await conexion.receive_text()  # solo sirve para notar cuando la app se va
    except (WebSocketDisconnect, RuntimeError):
        pass
    finally:
        canal.desconectar(conexion)
