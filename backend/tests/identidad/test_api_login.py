import pytest
from fastapi.testclient import TestClient

from app.identidad.api.dependencias import (
    get_hasher,
    get_notificador,
    get_repositorio_codigos,
    get_repositorio_estudiantes,
    get_tokens,
)
from app.main import create_app
from app.shared.infrastructure.database import get_db
from tests.identidad.fakes import (
    HasherFalso,
    NotificadorFalso,
    RepositorioDeCodigosEnMemoria,
    RepositorioEnMemoria,
    TokensFalsos,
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
    app.dependency_overrides[get_tokens] = TokensFalsos
    app.dependency_overrides[get_db] = SesionFalsa
    codigos = RepositorioDeCodigosEnMemoria()
    notificador = NotificadorFalso()
    app.dependency_overrides[get_repositorio_codigos] = lambda: codigos
    app.dependency_overrides[get_notificador] = lambda: notificador
    cliente = TestClient(app)
    cliente.post("/auth/registro", json=REGISTRO)
    cliente.post(
        "/auth/verificar",
        json={"correo": REGISTRO["correo"], "codigo": notificador.enviados[REGISTRO["correo"]]},
    )
    return cliente


def login(cliente, contrasena="Chaski2026"):
    return cliente.post(
        "/auth/login", json={"correo": "aalopezb@uce.edu.ec", "contrasena": contrasena}
    )


def test_login_correcto_devuelve_token_bearer(cliente):
    respuesta = login(cliente)

    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["token_type"] == "bearer"
    assert cuerpo["access_token"].startswith("token:")
    assert cuerpo["estudiante"]["correo"] == "aalopezb@uce.edu.ec"


def test_login_con_contrasena_incorrecta_devuelve_401(cliente):
    respuesta = login(cliente, "otra12345")

    assert respuesta.status_code == 401
    assert respuesta.json()["detail"] == "Correo o contraseña incorrectos"


def test_yo_con_token_devuelve_al_estudiante(cliente):
    token = login(cliente).json()["access_token"]

    respuesta = cliente.get("/auth/yo", headers={"Authorization": f"Bearer {token}"})

    assert respuesta.status_code == 200
    assert respuesta.json()["nombre_completo"] == "Abel López"


def test_yo_sin_token_devuelve_401(cliente):
    assert cliente.get("/auth/yo").status_code == 401


def test_yo_con_token_falso_devuelve_401(cliente):
    respuesta = cliente.get("/auth/yo", headers={"Authorization": "Bearer inventado"})

    assert respuesta.status_code == 401
