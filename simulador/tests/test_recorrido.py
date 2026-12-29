import json
import math
from datetime import UTC, datetime

import pytest
from recorrido import CAMPUS, METROS_POR_GRADO, RastreadorSimulado


def metros(a, b) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1]) * METROS_POR_GRADO


def posicion(rastreador):
    return rastreador.latitud, rastreador.longitud


def test_avanza_segun_la_velocidad():
    rastreador = RastreadorSimulado("CHK-0001", velocidad=2)

    rastreador.avanzar(10)

    assert metros(CAMPUS[0], posicion(rastreador)) == pytest.approx(20, abs=0.1)


def test_da_la_vuelta_y_nunca_sale_del_campus():
    rastreador = RastreadorSimulado("CHK-0001")

    for _ in range(500):
        rastreador.avanzar(5)
        assert min(metros(p, posicion(rastreador)) for p in CAMPUS) < 200


def test_alejarse_se_va_del_campus():
    rastreador = RastreadorSimulado("CHK-0001", alejarse=True)

    rastreador.avanzar(600)

    assert metros(CAMPUS[0], posicion(rastreador)) == pytest.approx(840, abs=1)


def test_una_ruta_de_un_punto_no_se_mueve():
    rastreador = RastreadorSimulado("CHK-0001", ruta=[CAMPUS[0]])

    rastreador.avanzar(60)

    assert posicion(rastreador) == CAMPUS[0]


def test_la_bateria_baja_y_no_pasa_de_cero():
    rastreador = RastreadorSimulado("CHK-0001", bateria=1, consumo_por_minuto=0.5)

    rastreador.avanzar(60)
    assert rastreador.bateria == 0.5
    rastreador.avanzar(600)
    assert rastreador.bateria == 0


def test_el_mensaje_es_json_con_fecha_y_error_pequeno():
    rastreador = RastreadorSimulado("CHK-0001")

    datos = json.loads(rastreador.mensaje(datetime(2027, 1, 5, 12, 0, tzinfo=UTC)))

    assert datos["fecha"] == "2027-01-05T12:00:00+00:00"
    assert datos["bateria"] == 100
    assert metros(CAMPUS[0], (datos["lat"], datos["lon"])) < 5


def test_el_topico_lleva_el_codigo():
    assert RastreadorSimulado("CHK-0007").topico == "chaski/rastreadores/CHK-0007/ubicacion"
