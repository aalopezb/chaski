from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from app.reportes.application.consultar_cercanos import ConsultarReportesCercanos
from app.reportes.domain.errores import CategoriaInvalida
from app.reportes.domain.reporte import Reporte
from tests.reportes.fakes import RepositorioDeReportesEnMemoria

UCE = (-0.2000, -78.5040)
# Cerca del ecuador, 0.001 grados son unos 111 metros.
CERCA = (-0.2010, -78.5040)
MEDIO = (-0.2050, -78.5040)
LEJOS = (-0.2500, -78.5040)


def reporte(punto, categoria="rojo", hace_dias=0) -> Reporte:
    nuevo = Reporte.crear(uuid4(), categoria, *punto)
    nuevo.creado_en = datetime.now(UTC) - timedelta(days=hace_dias)
    return nuevo


@pytest.fixture
def repositorio():
    return RepositorioDeReportesEnMemoria()


def consultar(repositorio, **filtros):
    return ConsultarReportesCercanos(repositorio).ejecutar(*UCE, **filtros)


def test_solo_devuelve_los_que_estan_dentro_del_radio(repositorio):
    cerca, lejos = reporte(CERCA), reporte(LEJOS)
    repositorio.guardar(cerca)
    repositorio.guardar(lejos)

    assert [c.reporte for c in consultar(repositorio, radio_metros=1000)] == [cerca]


def test_ordena_por_distancia_y_la_calcula_en_metros(repositorio):
    medio, cerca = reporte(MEDIO), reporte(CERCA)
    repositorio.guardar(medio)
    repositorio.guardar(cerca)

    cercanos = consultar(repositorio, radio_metros=1000)

    assert [c.reporte for c in cercanos] == [cerca, medio]
    assert cercanos[0].distancia_metros == pytest.approx(111, abs=1)


def test_filtra_por_categoria(repositorio):
    rojo, verde = reporte(CERCA, "rojo"), reporte(CERCA, "verde")
    repositorio.guardar(rojo)
    repositorio.guardar(verde)

    assert [c.reporte for c in consultar(repositorio, categoria="verde")] == [verde]


def test_no_devuelve_reportes_antiguos(repositorio):
    repositorio.guardar(reporte(CERCA, hace_dias=31))

    assert consultar(repositorio) == []


def test_una_categoria_que_no_existe_da_error(repositorio):
    with pytest.raises(CategoriaInvalida):
        consultar(repositorio, categoria="morado")
