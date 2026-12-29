from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.config import Settings, get_settings
from app.identidad.api.dependencias import get_repositorio_estudiantes
from app.identidad.domain.estudiante import Estudiante
from app.reportes.api.dependencias import get_canal
from app.reportes.infrastructure.canal_websocket import CanalDeReportes

REPORTE = {"categoria": "rojo", "latitud": -0.2001, "longitud": -78.5035}
CENTRO = {"latitud": -0.2, "longitud": -78.504}


@pytest.fixture
def moderador(app):
    """Otra persona con sesión, cuyo correo está en MODERADORES."""
    persona = Estudiante.registrar("Sebastian", "Benalcazar", "mod@uce.edu.ec", "hash", "hash")
    app.dependency_overrides[get_repositorio_estudiantes]().guardar(persona)
    app.dependency_overrides[get_settings] = lambda: Settings(
        moderadores="otro@uce.edu.ec, Mod@uce.edu.ec"
    )
    canal = CanalDeReportes()
    app.dependency_overrides[get_canal] = lambda: canal
    return TestClient(app, headers={"Authorization": f"Bearer token:{persona.id}"})


def test_ninguna_respuesta_revela_al_autor(cliente, moderador, estudiante):
    creado = cliente.post("/reportes", json=REPORTE)
    visto_por_otro = moderador.get("/reportes/cercanos", params=CENTRO)

    for respuesta in (creado, visto_por_otro):
        assert str(estudiante.id) not in respuesta.text
        assert "autor" not in respuesta.text
        assert "López" not in respuesta.text


def test_cada_quien_sabe_cuales_son_los_suyos(cliente, moderador):
    assert cliente.post("/reportes", json=REPORTE).json()["es_mio"] is True

    assert cliente.get("/reportes/cercanos", params=CENTRO).json()[0]["es_mio"] is True
    assert moderador.get("/reportes/cercanos", params=CENTRO).json()[0]["es_mio"] is False


def test_un_reporte_falso_deja_de_salir_en_el_mapa(cliente, moderador):
    reporte_id = cliente.post("/reportes", json=REPORTE).json()["id"]

    assert moderador.post(f"/reportes/{reporte_id}/falso").status_code == 204
    assert cliente.get("/reportes/cercanos", params=CENTRO).json() == []


def test_un_estudiante_comun_no_puede_moderar(cliente, moderador):
    reporte_id = cliente.post("/reportes", json=REPORTE).json()["id"]

    assert cliente.post(f"/reportes/{reporte_id}/falso").status_code == 403
    assert len(cliente.get("/reportes/cercanos", params=CENTRO).json()) == 1


def test_un_reporte_que_no_existe_devuelve_404(moderador):
    assert moderador.post(f"/reportes/{uuid4()}/falso").status_code == 404


def test_los_conectados_reciben_el_retiro(cliente, moderador, estudiante):
    with cliente, cliente.websocket_connect("/ws/reportes") as conexion:
        conexion.send_json({"token": f"token:{estudiante.id}"})
        conexion.receive_json()

        reporte_id = cliente.post("/reportes", json=REPORTE).json()["id"]
        assert conexion.receive_json()["reporte"]["es_mio"] is True

        cliente.post(
            f"/reportes/{reporte_id}/falso",
            headers={"Authorization": moderador.headers["Authorization"]},
        )
        assert conexion.receive_json() == {"tipo": "reporte_retirado", "id": reporte_id}
