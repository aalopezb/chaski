from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Punto, Ubicacion
from app.pertenencias.infrastructure.repositorio_sqlalchemy import (
    RepositorioDeRastreadoresSQLAlchemy,
)

pytestmark = pytest.mark.db


@pytest.fixture
def repositorio(db):
    return RepositorioDeRastreadoresSQLAlchemy(db)


@pytest.fixture
def mochila(repositorio):
    rastreador = Rastreador("CHK-9901", uuid4(), "Mochila")
    repositorio.guardar(rastreador)
    return rastreador


def ubicacion(hace_minutos: int) -> Ubicacion:
    fecha = datetime.now(UTC) - timedelta(minutes=hace_minutos)
    return Ubicacion(Punto(-0.199, -78.5045), 87, fecha)


def test_guardar_y_buscar_por_codigo(repositorio, mochila):
    recuperado = repositorio.buscar_por_codigo("CHK-9901")

    assert recuperado == mochila
    assert recuperado.nombre_pertenencia == "Mochila"
    assert recuperado.ultima_ubicacion is None
    assert repositorio.buscar_por_codigo("CHK-9999") is None


def test_el_historial_va_de_la_mas_reciente_a_la_mas_antigua(repositorio, mochila):
    antigua, reciente = ubicacion(10), ubicacion(1)
    repositorio.agregar_ubicacion(mochila.id, reciente)
    repositorio.agregar_ubicacion(mochila.id, antigua)

    assert repositorio.historial(mochila.id) == [reciente, antigua]
    assert repositorio.obtener(mochila.id).ultima_ubicacion == reciente


def test_la_misma_ubicacion_no_se_guarda_dos_veces(repositorio, mochila):
    repetida = ubicacion(1)

    assert repositorio.agregar_ubicacion(mochila.id, repetida) is True
    assert repositorio.agregar_ubicacion(mochila.id, repetida) is False
    assert len(repositorio.historial(mochila.id)) == 1


def test_listar_por_dueno_no_devuelve_los_de_otros(repositorio, mochila):
    repositorio.guardar(Rastreador("CHK-9902", uuid4(), "Laptop"))

    assert repositorio.listar_por_dueno(mochila.dueno_id) == [mochila]
