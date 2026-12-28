import asyncio
from uuid import uuid4

from app.reportes.infrastructure.canal_websocket import CanalDeReportes


class ConexionFalsa:
    def __init__(self, rota=False):
        self.rota = rota
        self.recibidos = []

    async def send_json(self, mensaje):
        if self.rota:
            raise RuntimeError("conexión cerrada")
        self.recibidos.append(mensaje)


def test_todos_los_conectados_reciben_el_mensaje():
    canal = CanalDeReportes()
    ana, luis = ConexionFalsa(), ConexionFalsa()
    canal.conectar(ana, uuid4())
    canal.conectar(luis, uuid4())

    asyncio.run(canal.difundir(lambda _quien: {"tipo": "prueba"}))

    assert ana.recibidos == luis.recibidos == [{"tipo": "prueba"}]


def test_el_mensaje_se_puede_armar_para_cada_estudiante():
    canal = CanalDeReportes()
    conexion, estudiante_id = ConexionFalsa(), uuid4()
    canal.conectar(conexion, estudiante_id)

    asyncio.run(canal.difundir(lambda quien: {"para": quien}))

    assert conexion.recibidos == [{"para": estudiante_id}]


def test_una_conexion_rota_se_quita_y_no_afecta_a_las_demas():
    canal = CanalDeReportes()
    rota, sana = ConexionFalsa(rota=True), ConexionFalsa()
    canal.conectar(rota, uuid4())
    canal.conectar(sana, uuid4())

    asyncio.run(canal.difundir(lambda _quien: {"tipo": "prueba"}))

    assert len(sana.recibidos) == 1
    assert len(canal) == 1
