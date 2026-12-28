"""Cliente de la API de Reportes con una sesión iniciada y repositorio en memoria."""

import pytest
from fastapi.testclient import TestClient

from app.identidad.api.dependencias import get_repositorio_estudiantes, get_tokens
from app.identidad.domain.estudiante import Estudiante
from app.main import create_app
from app.reportes.api.dependencias import get_repositorio_reportes
from app.shared.infrastructure.database import get_db
from tests.identidad.fakes import RepositorioEnMemoria, TokensFalsos
from tests.reportes.fakes import RepositorioDeReportesEnMemoria


class SesionFalsa:
    def commit(self):
        pass


@pytest.fixture
def repositorio():
    return RepositorioDeReportesEnMemoria()


@pytest.fixture
def estudiante():
    estudiante = Estudiante.registrar("Abel", "López", "aalopezb@uce.edu.ec", "hash", "hash")
    estudiante.verificar()
    return estudiante


@pytest.fixture
def app(repositorio, estudiante):
    app = create_app()
    estudiantes = RepositorioEnMemoria()
    estudiantes.guardar(estudiante)
    app.dependency_overrides[get_repositorio_estudiantes] = lambda: estudiantes
    app.dependency_overrides[get_tokens] = TokensFalsos
    app.dependency_overrides[get_repositorio_reportes] = lambda: repositorio
    app.dependency_overrides[get_db] = SesionFalsa
    return app


@pytest.fixture
def anonimo(app):
    """Cliente sin token."""
    return TestClient(app)


@pytest.fixture
def cliente(app, estudiante):
    """Cliente con la sesión de `estudiante`."""
    return TestClient(app, headers={"Authorization": f"Bearer token:{estudiante.id}"})
