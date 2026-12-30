"""API completa contra PostgreSQL real: lo único falso es el envío del correo."""

import pytest
from fastapi.testclient import TestClient

from app.identidad.api.dependencias import get_notificador
from app.main import create_app
from app.shared.infrastructure.database import get_db
from tests.identidad.fakes import NotificadorFalso

CONTRASENA = "Chaski2026"


@pytest.fixture
def notificador():
    return NotificadorFalso()


@pytest.fixture
def api(db, notificador):
    app = create_app()
    app.dependency_overrides[get_db] = lambda: db
    app.dependency_overrides[get_notificador] = lambda: notificador
    return TestClient(app)


@pytest.fixture
def registrar(api):
    """Función que registra una cuenta y devuelve la respuesta."""

    def _registrar(correo: str, **cambios):
        datos = {
            "nombre": "Prueba",
            "apellido": "Chaski",
            "correo": correo,
            "codigo_dactilar": "V4343V",
            "contrasena": CONTRASENA,
        }
        return api.post("/auth/registro", json={**datos, **cambios})

    return _registrar


@pytest.fixture
def iniciar_sesion(api, registrar, notificador):
    """Función que registra, verifica y entra. Devuelve la cabecera con el token."""

    def _iniciar(correo: str) -> dict[str, str]:
        registrar(correo)
        codigo = notificador.enviados[correo]
        api.post("/auth/verificar", json={"correo": correo, "codigo": codigo})
        login = api.post("/auth/login", json={"correo": correo, "contrasena": CONTRASENA})
        return {"Authorization": f"Bearer {login.json()['access_token']}"}

    return _iniciar
