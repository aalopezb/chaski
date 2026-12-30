"""Registro, verificación y login de principio a fin."""

import pytest
from sqlalchemy import select

from app.identidad.infrastructure.modelos import EstudianteModelo
from tests.integracion.conftest import CONTRASENA

pytestmark = pytest.mark.db

CORREO = "prueba.integracion@uce.edu.ec"


def test_registro_verificacion_y_login(api, registrar, notificador):
    assert registrar(CORREO).status_code == 201

    credenciales = {"correo": CORREO, "contrasena": CONTRASENA}
    assert api.post("/auth/login", json=credenciales).status_code == 403

    codigo = notificador.enviados[CORREO]
    verificado = api.post("/auth/verificar", json={"correo": CORREO, "codigo": codigo})
    assert verificado.json()["verificado"] is True

    login = api.post("/auth/login", json=credenciales)
    assert login.status_code == 200
    token = login.json()["access_token"]
    yo = api.get("/auth/yo", headers={"Authorization": f"Bearer {token}"})
    assert yo.json()["correo"] == CORREO


def test_los_secretos_se_guardan_cifrados(db, registrar):
    registrar(CORREO)

    fila = db.scalar(select(EstudianteModelo).where(EstudianteModelo.correo == CORREO))

    assert fila.hash_contrasena.startswith("$argon2id$")
    assert fila.hash_codigo_dactilar.startswith("$argon2id$")


def test_un_correo_no_se_registra_dos_veces(registrar):
    registrar(CORREO)

    assert registrar(CORREO.upper()).status_code == 409


@pytest.mark.parametrize(
    "malo",
    [{"correo": "alguien@gmail.com"}, {"codigo_dactilar": "123456"}, {"contrasena": "corta"}],
)
def test_datos_invalidos_devuelven_422(registrar, malo):
    correo = malo.pop("correo", CORREO)

    assert registrar(correo, **malo).status_code == 422


def test_cinco_codigos_malos_bloquean_el_codigo(api, registrar, notificador):
    registrar(CORREO)
    correcto = notificador.enviados[CORREO]
    malo = "000000" if correcto != "000000" else "111111"

    for _ in range(5):
        respuesta = api.post("/auth/verificar", json={"correo": CORREO, "codigo": malo})
        assert respuesta.status_code == 400

    bloqueado = api.post("/auth/verificar", json={"correo": CORREO, "codigo": correcto})
    assert bloqueado.status_code == 410
