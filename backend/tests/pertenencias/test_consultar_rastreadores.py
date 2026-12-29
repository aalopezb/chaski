from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from app.pertenencias.application.consultar_rastreadores import (
    ConsultarHistorial,
    ListarMisRastreadores,
    RastreadorNoEncontrado,
)
from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Punto, Ubicacion
from tests.pertenencias.fakes import RepositorioDeRastreadoresEnMemoria

ANA, LUIS = uuid4(), uuid4()


@pytest.fixture
def repositorio():
    return RepositorioDeRastreadoresEnMemoria()


@pytest.fixture
def mochila(repositorio):
    rastreador = Rastreador("CHK-0001", ANA, "Mochila")
    repositorio.guardar(rastreador)
    for minutos in range(5):
        fecha = datetime.now(UTC) - timedelta(minutes=minutos)
        repositorio.agregar_ubicacion(rastreador.id, Ubicacion(Punto(-0.2, -78.5), 80, fecha))
    return rastreador


def test_cada_quien_ve_solo_sus_rastreadores(repositorio, mochila):
    caso_de_uso = ListarMisRastreadores(repositorio)

    assert caso_de_uso.ejecutar(ANA) == [mochila]
    assert caso_de_uso.ejecutar(LUIS) == []


def test_el_historial_respeta_el_limite(repositorio, mochila):
    historial = ConsultarHistorial(repositorio).ejecutar(ANA, mochila.id, limite=3)

    assert len(historial) == 3
    assert historial[0].registrada_en > historial[-1].registrada_en


def test_no_se_puede_ver_el_historial_de_otra_persona(repositorio, mochila):
    caso_de_uso = ConsultarHistorial(repositorio)

    with pytest.raises(RastreadorNoEncontrado):
        caso_de_uso.ejecutar(LUIS, mochila.id, limite=10)
    with pytest.raises(RastreadorNoEncontrado):
        caso_de_uso.ejecutar(ANA, uuid4(), limite=10)
