from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.main import create_app
from app.shared.infrastructure.database import get_db


class SesionFalsa:
    def __init__(self, falla: bool = False):
        self.falla = falla

    def execute(self, _consulta):
        if self.falla:
            raise OperationalError("SELECT 1", {}, Exception("sin conexión"))


def cliente_con(sesion) -> TestClient:
    app = create_app()
    app.dependency_overrides[get_db] = lambda: sesion
    return TestClient(app)


def test_health_responde_ok_si_la_base_responde():
    respuesta = cliente_con(SesionFalsa()).get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok", "base_de_datos": "ok"}


def test_health_responde_503_si_la_base_no_responde():
    respuesta = cliente_con(SesionFalsa(falla=True)).get("/health")

    assert respuesta.status_code == 503
    assert respuesta.json()["base_de_datos"] == "sin conexión"
