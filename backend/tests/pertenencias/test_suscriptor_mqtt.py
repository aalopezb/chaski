import json
from datetime import UTC, datetime

import pytest

from app.pertenencias.application.registrar_ubicacion import RastreadorDesconocido
from app.pertenencias.infrastructure.suscriptor_mqtt import (
    MensajeInvalido,
    SuscriptorMQTT,
    leer_mensaje,
)

TOPICO = "chaski/rastreadores/CHK-0001/ubicacion"
# El mismo contrato que publica el simulador (simulador/README.md).
MENSAJE = {"lat": -0.199, "lon": -78.5045, "bateria": 87, "fecha": "2026-12-28T12:00:00+00:00"}


def contenido(**cambios) -> bytes:
    return json.dumps({**MENSAJE, **cambios}).encode()


def test_lee_el_codigo_del_topico_y_los_datos_del_json():
    datos = leer_mensaje(TOPICO, contenido())

    assert datos.codigo == "CHK-0001"
    assert (datos.latitud, datos.longitud, datos.bateria) == (-0.199, -78.5045, 87)
    assert datos.registrada_en == datetime(2026, 12, 28, 12, 0, tzinfo=UTC)


@pytest.mark.parametrize(
    "malo",
    [b"", b"no es json", b"[]", b"{}", b"\xff\xfe\xfa", contenido(fecha="ayer"), b"5"],
)
def test_un_contenido_mal_formado_da_error(malo):
    with pytest.raises(MensajeInvalido):
        leer_mensaje(TOPICO, malo)


def test_un_topico_ajeno_da_error():
    with pytest.raises(MensajeInvalido):
        leer_mensaje("chaski/otra/cosa", contenido())


def test_procesar_entrega_los_datos_al_caso_de_uso():
    recibidos = []

    SuscriptorMQTT(recibidos.append).procesar(TOPICO, contenido())

    assert [d.codigo for d in recibidos] == ["CHK-0001"]


@pytest.mark.parametrize("error", [RastreadorDesconocido("CHK-0001"), RuntimeError("sin base")])
def test_un_error_no_detiene_al_suscriptor(error):
    def falla(_datos):
        raise error

    SuscriptorMQTT(falla).procesar(TOPICO, contenido())  # no lanza nada
