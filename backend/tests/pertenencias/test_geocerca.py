import pytest

from app.pertenencias.domain.errores import RadioInvalido
from app.pertenencias.domain.geocerca import Geocerca
from app.pertenencias.domain.ubicacion import Punto

FACULTAD = Punto(-0.2000, -78.5040)


def test_contiene_un_punto_cercano_y_no_uno_lejano():
    zona = Geocerca(FACULTAD, radio_metros=150)

    assert zona.contiene(FACULTAD)
    assert zona.contiene(Punto(-0.2010, -78.5040))  # a unos 111 metros
    assert not zona.contiene(Punto(-0.2020, -78.5040))  # a unos 222 metros


@pytest.mark.parametrize("radio", [0, 29, 5001])
def test_radio_fuera_de_rango(radio):
    with pytest.raises(RadioInvalido):
        Geocerca(FACULTAD, radio)
