import pytest
from starlette.websockets import WebSocketDisconnect

from app.reportes.api.dependencias import get_canal
from app.reportes.infrastructure.canal_websocket import CanalDeReportes

REPORTE = {"categoria": "rojo", "latitud": -0.2001, "longitud": -78.5035}


@pytest.fixture
def canal(app):
    canal = CanalDeReportes()
    app.dependency_overrides[get_canal] = lambda: canal
    return canal


def test_un_conectado_recibe_cada_reporte_nuevo(cliente, canal, estudiante):
    with cliente, cliente.websocket_connect("/ws/reportes") as conexion:
        conexion.send_json({"token": f"token:{estudiante.id}"})
        assert conexion.receive_json() == {"tipo": "conectado"}

        creado = cliente.post("/reportes", json=REPORTE).json()

        evento = conexion.receive_json()
        assert evento["tipo"] == "reporte_nuevo"
        assert evento["reporte"]["id"] == creado["id"]
        assert evento["reporte"]["categoria"] == "rojo"


def test_un_reporte_invalido_no_avisa_a_nadie(cliente, canal, estudiante):
    with cliente, cliente.websocket_connect("/ws/reportes") as conexion:
        conexion.send_json({"token": f"token:{estudiante.id}"})
        conexion.receive_json()

        cliente.post("/reportes", json={**REPORTE, "categoria": "morado"})
        valido = cliente.post("/reportes", json=REPORTE).json()

        # El primer evento que llega es el del reporte válido.
        assert conexion.receive_json()["reporte"]["id"] == valido["id"]


@pytest.mark.parametrize("saludo", [{"token": "inventado"}, {}, ["token"], {"token": None}])
def test_sin_un_token_valido_se_cierra_con_4401(anonimo, canal, saludo):
    with anonimo.websocket_connect("/ws/reportes") as conexion:
        conexion.send_json(saludo)
        with pytest.raises(WebSocketDisconnect) as cierre:
            conexion.receive_json()

    assert cierre.value.code == 4401
    assert len(canal) == 0


def test_al_salir_se_quita_del_canal(cliente, canal, estudiante):
    with cliente:
        with cliente.websocket_connect("/ws/reportes") as conexion:
            conexion.send_json({"token": f"token:{estudiante.id}"})
            conexion.receive_json()
            assert len(canal) == 1

        assert len(canal) == 0
