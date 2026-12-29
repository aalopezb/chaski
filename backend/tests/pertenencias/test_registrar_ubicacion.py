from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from app.pertenencias.application.registrar_ubicacion import (
    DatosDeUbicacion,
    RastreadorDesconocido,
    RegistrarUbicacion,
)
from app.pertenencias.domain.errores import UbicacionInvalida
from app.pertenencias.domain.rastreador import Rastreador
from tests.pertenencias.fakes import RepositorioDeRastreadoresEnMemoria


@pytest.fixture
def repositorio():
    return RepositorioDeRastreadoresEnMemoria()


@pytest.fixture
def mochila(repositorio):
    rastreador = Rastreador("CHK-0001", uuid4(), "Mochila")
    repositorio.guardar(rastreador)
    return rastreador


def datos(**cambios) -> DatosDeUbicacion:
    base = {
        "codigo": "CHK-0001",
        "latitud": -0.199,
        "longitud": -78.5045,
        "bateria": 87,
        "registrada_en": datetime.now(UTC),
    }
    return DatosDeUbicacion(**{**base, **cambios})


def test_guarda_en_el_historial_y_actualiza_la_ultima(repositorio, mochila):
    RegistrarUbicacion(repositorio).ejecutar(datos())

    [guardada] = repositorio.historial(mochila.id)
    assert guardada.bateria == 87
    assert mochila.ultima_ubicacion == guardada


def test_un_mensaje_repetido_se_guarda_una_vez(repositorio, mochila):
    caso_de_uso, repetido = RegistrarUbicacion(repositorio), datos()

    caso_de_uso.ejecutar(repetido)
    caso_de_uso.ejecutar(repetido)

    assert len(repositorio.historial(mochila.id)) == 1


def test_un_mensaje_atrasado_no_cambia_la_ultima_ubicacion(repositorio, mochila):
    caso_de_uso, ahora = RegistrarUbicacion(repositorio), datetime.now(UTC)

    caso_de_uso.ejecutar(datos(registrada_en=ahora))
    caso_de_uso.ejecutar(datos(registrada_en=ahora - timedelta(minutes=5)))

    assert len(repositorio.historial(mochila.id)) == 2
    assert mochila.ultima_ubicacion.registrada_en == ahora


def test_un_rastreador_que_no_existe_da_error(repositorio):
    with pytest.raises(RastreadorDesconocido):
        RegistrarUbicacion(repositorio).ejecutar(datos(codigo="CHK-9999"))


def test_con_datos_invalidos_no_guarda_nada(repositorio, mochila):
    with pytest.raises(UbicacionInvalida):
        RegistrarUbicacion(repositorio).ejecutar(datos(bateria=150))

    assert repositorio.historial(mochila.id) == []
