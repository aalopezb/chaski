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
LOGIN = {"correo": REGISTRO["correo"], "contrasena": REGISTRO["contrasena"]}


class SesionFalsa:
    def commit(self):
        pass


@pytest.fixture
def notificador():
    return NotificadorFalso()


@pytest.fixture
def cliente(notificador):
    app = create_app()
    estudiantes = RepositorioEnMemoria()
    codigos = RepositorioDeCodigosEnMemoria()
    app.dependency_overrides[get_repositorio_estudiantes] = lambda: estudiantes
    app.dependency_overrides[get_repositorio_codigos] = lambda: codigos
    app.dependency_overrides[get_notificador] = lambda: notificador
    app.dependency_overrides[get_hasher] = HasherFalso
    app.dependency_overrides[get_tokens] = TokensFalsos
    app.dependency_overrides[get_db] = SesionFalsa
    cliente = TestClient(app)
    cliente.post("/auth/registro", json=REGISTRO)
    return cliente


def test_el_registro_envia_un_codigo(notificador, cliente):
    assert len(notificador.enviados[REGISTRO["correo"]]) == 6


def test_sin_verificar_el_login_devuelve_403(cliente):
    respuesta = cliente.post("/auth/login", json=LOGIN)

    assert respuesta.status_code == 403


def test_verificar_y_luego_entrar(notificador, cliente):
    codigo = notificador.enviados[REGISTRO["correo"]]

    verificado = cliente.post(
        "/auth/verificar", json={"correo": REGISTRO["correo"], "codigo": codigo}
    )
    login = cliente.post("/auth/login", json=LOGIN)

    assert verificado.status_code == 200
    assert verificado.json()["verificado"] is True
    assert login.status_code == 200


def test_codigo_incorrecto_devuelve_400(notificador, cliente):
    correcto = notificador.enviados[REGISTRO["correo"]]
    incorrecto = "000000" if correcto != "000000" else "111111"

    respuesta = cliente.post(
        "/auth/verificar", json={"correo": REGISTRO["correo"], "codigo": incorrecto}
    )

    assert respuesta.status_code == 400
    assert "Te quedan 4 intentos" in respuesta.json()["detail"]


def test_codigo_con_letras_devuelve_422(cliente):
    respuesta = cliente.post(
        "/auth/verificar", json={"correo": REGISTRO["correo"], "codigo": "12A456"}
    )

    assert respuesta.status_code == 422


def test_reenviar_codigo_responde_igual_aunque_el_correo_no_exista(cliente):
    existe = cliente.post("/auth/reenviar-codigo", json={"correo": REGISTRO["correo"]})
    no_existe = cliente.post("/auth/reenviar-codigo", json={"correo": "nadie@uce.edu.ec"})

    assert existe.status_code == no_existe.status_code == 200
    assert existe.json() == no_existe.json()
