from datetime import UTC, datetime, timedelta

import pytest

from app.pertenencias.domain.errores import PuntoInvalido, UbicacionInvalida
from app.pertenencias.domain.ubicacion import Punto, Ubicacion

UCE = Punto(-0.2000, -78.5040)


def test_distancia_entre_dos_puntos():
    assert UCE.distancia_metros(Punto(-0.2010, -78.5040)) == pytest.approx(111, abs=1)


def test_wkt_va_en_orden_longitud_latitud():
    assert UCE.como_wkt() == "POINT(-78.504 -0.2)"


@pytest.mark.parametrize(("latitud", "longitud"), [(91, 0), (0, 181), ("0", 0), (float("nan"), 0)])
def test_punto_invalido(latitud, longitud):
    with pytest.raises(PuntoInvalido):
        Punto(latitud, longitud)


@pytest.mark.parametrize("bateria", [-1, 101, 50.5, "80"])
def test_bateria_fuera_de_rango(bateria):
    with pytest.raises(UbicacionInvalida):
        Ubicacion(UCE, bateria, datetime.now(UTC))


def test_no_acepta_fechas_futuras_pero_tolera_un_reloj_adelantado():
    ahora = datetime.now(UTC)

    Ubicacion(UCE, 80, ahora + timedelta(minutes=2))
    with pytest.raises(UbicacionInvalida):
        Ubicacion(UCE, 80, ahora + timedelta(hours=1))


def test_exige_zona_horaria():
    with pytest.raises(UbicacionInvalida):
        Ubicacion(UCE, 80, datetime(2026, 1, 1))
