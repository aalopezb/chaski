import pytest

from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.errores import CoordenadaInvalida

UCE = Coordenada(-0.2001, -78.5035)


def test_crea_una_coordenada_valida():
    assert UCE.latitud == -0.2001
    assert UCE.longitud == -78.5035


@pytest.mark.parametrize(("latitud", "longitud"), [(-91, 0), (91, 0), (0, -181), (0, 181)])
def test_rechaza_valores_fuera_de_rango(latitud, longitud):
    with pytest.raises(CoordenadaInvalida):
        Coordenada(latitud, longitud)


def test_rechaza_valores_que_no_son_numeros():
    with pytest.raises(CoordenadaInvalida):
        Coordenada("-0.2", "-78.5")


def test_es_inmutable():
    with pytest.raises(AttributeError):
        UCE.latitud = 0


def test_dos_coordenadas_iguales_son_iguales():
    assert Coordenada(-0.2001, -78.5035) == UCE


def test_distancia_a_si_misma_es_cero():
    assert UCE.distancia_metros(UCE) == 0


def test_distancia_de_cien_metros_aproximada():
    # 0.0009 grados de latitud son unos 100 metros
    otra = Coordenada(UCE.latitud + 0.0009, UCE.longitud)
    assert 95 < UCE.distancia_metros(otra) < 105


def test_wkt_va_en_orden_longitud_latitud():
    assert UCE.como_wkt() == "POINT(-78.5035 -0.2001)"
