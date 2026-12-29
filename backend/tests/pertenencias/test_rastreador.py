from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from app.pertenencias.domain.errores import (
    CodigoDeRastreadorInvalido,
    NombreDePertenenciaInvalido,
)
from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Punto, Ubicacion


def rastreador(**cambios) -> Rastreador:
    datos = {"codigo": "CHK-0001", "dueno_id": uuid4(), "nombre_pertenencia": "Mochila"}
    return Rastreador(**{**datos, **cambios})


def ubicacion(hace_minutos=0, bateria=80) -> Ubicacion:
    return Ubicacion(
        Punto(-0.2, -78.504), bateria, datetime.now(UTC) - timedelta(minutes=hace_minutos)
    )


def test_normaliza_el_codigo_y_el_nombre():
    nuevo = rastreador(codigo=" chk-0001 ", nombre_pertenencia="  Mochila   negra ")

    assert nuevo.codigo == "CHK-0001"
    assert nuevo.nombre_pertenencia == "Mochila negra"


@pytest.mark.parametrize("codigo", ["", "CHK-1", "ABC-0001", "CHK-0001/#", "CHK-00011"])
def test_codigo_invalido(codigo):
    with pytest.raises(CodigoDeRastreadorInvalido):
        rastreador(codigo=codigo)


@pytest.mark.parametrize("nombre", ["", "   ", "x" * 41])
def test_nombre_invalido(nombre):
    with pytest.raises(NombreDePertenenciaInvalido):
        rastreador(nombre_pertenencia=nombre)


def test_un_mensaje_atrasado_no_reemplaza_la_ultima_ubicacion():
    mochila, reciente = rastreador(), ubicacion(hace_minutos=1)

    assert mochila.registrar_ubicacion(reciente) is True
    assert mochila.registrar_ubicacion(ubicacion(hace_minutos=30)) is False
    assert mochila.ultima_ubicacion == reciente


def test_bateria_baja_desde_20_por_ciento():
    mochila = rastreador()
    assert mochila.bateria_baja() is False

    mochila.registrar_ubicacion(ubicacion(bateria=20))
    assert mochila.bateria_baja() is True


def test_en_linea_si_envio_algo_hace_menos_de_10_minutos():
    assert rastreador().en_linea() is False
    assert rastreador(ultima_ubicacion=ubicacion(hace_minutos=9)).en_linea() is True
    assert rastreador(ultima_ubicacion=ubicacion(hace_minutos=11)).en_linea() is False
