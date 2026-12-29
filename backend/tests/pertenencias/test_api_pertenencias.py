from datetime import UTC, datetime
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.identidad.api.dependencias import get_repositorio_estudiantes, get_tokens
from app.identidad.domain.estudiante import Estudiante
from app.main import create_app
from app.pertenencias.api.dependencias import get_repositorio_rastreadores
from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Punto, Ubicacion
from tests.identidad.fakes import RepositorioEnMemoria, TokensFalsos
from tests.pertenencias.fakes import RepositorioDeRastreadoresEnMemoria

URL = "/pertenencias/rastreadores"


@pytest.fixture
def estudiante():
    return Estudiante.registrar("Xavier", "Andrade", "xaandrade@uce.edu.ec", "hash", "hash")


@pytest.fixture
def repositorio():
    return RepositorioDeRastreadoresEnMemoria()


@pytest.fixture
def cliente(estudiante, repositorio):
    app = create_app()
    estudiantes = RepositorioEnMemoria()
    estudiantes.guardar(estudiante)
    app.dependency_overrides[get_repositorio_estudiantes] = lambda: estudiantes
    app.dependency_overrides[get_tokens] = TokensFalsos
    app.dependency_overrides[get_repositorio_rastreadores] = lambda: repositorio
    return TestClient(app, headers={"Authorization": f"Bearer token:{estudiante.id}"})


@pytest.fixture
def mochila(estudiante, repositorio):
    ubicacion = Ubicacion(Punto(-0.199, -78.5045), 15, datetime.now(UTC))
    rastreador = Rastreador("CHK-0001", estudiante.id, "Mochila", ultima_ubicacion=ubicacion)
    repositorio.guardar(rastreador)
    repositorio.agregar_ubicacion(rastreador.id, ubicacion)
    return rastreador


def test_lista_mis_rastreadores_con_su_estado(cliente, repositorio, mochila):
    repositorio.guardar(Rastreador("CHK-0002", uuid4(), "Laptop de otra persona"))

    [rastreador] = cliente.get(URL).json()

    assert rastreador["nombre_pertenencia"] == "Mochila"
    assert rastreador["en_linea"] is True
    assert rastreador["bateria_baja"] is True
    assert rastreador["ultima_ubicacion"]["latitud"] == -0.199


def test_un_rastreador_nuevo_todavia_no_tiene_ubicacion(cliente, repositorio, estudiante):
    repositorio.guardar(Rastreador("CHK-0003", estudiante.id, "Bolso"))

    [rastreador] = cliente.get(URL).json()

    assert rastreador["ultima_ubicacion"] is None
    assert rastreador["en_linea"] is False


def test_historial_de_ubicaciones(cliente, mochila):
    respuesta = cliente.get(f"{URL}/{mochila.id}/ubicaciones")

    assert respuesta.status_code == 200
    assert [u["bateria"] for u in respuesta.json()] == [15]


def test_el_rastreador_de_otra_persona_devuelve_404(cliente, repositorio):
    ajeno = Rastreador("CHK-0002", uuid4(), "Laptop")
    repositorio.guardar(ajeno)

    assert cliente.get(f"{URL}/{ajeno.id}/ubicaciones").status_code == 404


def test_sin_sesion_devuelve_401(cliente):
    assert cliente.get(URL, headers={"Authorization": ""}).status_code == 401
