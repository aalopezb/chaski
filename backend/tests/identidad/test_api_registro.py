import pytest
from fastapi.testclient import TestClient

from app.identidad.api.dependencias import (
    get_hasher,
    get_notificador,
    get_repositorio_codigos,
    get_repositorio_estudiantes,
)
from app.main import create_app
from app.shared.infrastructure.database import get_db
from tests.identidad.fakes import (
    HasherFalso,
    NotificadorFalso,
    RepositorioDeCodigosEnMemoria,
    RepositorioEnMemoria,
)

REGISTRO = {
    "nombre": "Abel",
    "apellido": "López",
    "correo": "aalopezb@uce.edu.ec",
    "codigo_dactilar": "V4343V",
    "contrasena": "Chaski2026",
}


class SesionFalsa:
    def commit(self):
        pass


@pytest.fixture
def cliente():
    app = create_app()
    repositorio = RepositorioEnMemoria()
    app.dependency_overrides[get_repositorio_estudiantes] = lambda: repositorio
    app.dependency_overrides[get_hasher] = HasherFalso
    app.dependency_overrides[get_db] = SesionFalsa
    codigos = RepositorioDeCodigosEnMemoria()
    app.dependency_overrides[get_repositorio_codigos] = lambda: codigos
    app.dependency_overrides[get_notificador] = lambda: NotificadorFalso()
    return TestClient(app)


def test_registro_exitoso_devuelve_201(cliente):
    respuesta = cliente.post("/auth/registro", json=REGISTRO)

    assert respuesta.status_code == 201
    cuerpo = respuesta.json()
    assert cuerpo["nombre_completo"] == "Abel López"
    assert cuerpo["correo"] == "aalopezb@uce.edu.ec"
    assert cuerpo["verificado"] is False
    assert "contrasena" not in cuerpo
    assert "hash_contrasena" not in cuerpo


def test_correo_repetido_devuelve_409(cliente):
    cliente.post("/auth/registro", json=REGISTRO)

    respuesta = cliente.post("/auth/registro", json=REGISTRO)

    assert respuesta.status_code == 409


def test_correo_no_institucional_devuelve_422_con_mensaje(cliente):
    respuesta = cliente.post("/auth/registro", json={**REGISTRO, "correo": "abel@gmail.com"})

    assert respuesta.status_code == 422
    assert "institucional" in respuesta.json()["detail"]


def test_falta_un_campo_devuelve_422(cliente):
    sin_codigo = {k: v for k, v in REGISTRO.items() if k != "codigo_dactilar"}

    assert cliente.post("/auth/registro", json=sin_codigo).status_code == 422
