import pytest

CENTRO = {"latitud": -0.2000, "longitud": -78.5040}


@pytest.fixture
def con_reportes(cliente):
    for categoria, latitud in [("rojo", -0.2010), ("verde", -0.2020), ("rojo", -0.2500)]:
        cliente.post(
            "/reportes",
            json={"categoria": categoria, "latitud": latitud, "longitud": -78.5040},
        )
    return cliente


def test_devuelve_solo_los_del_radio_con_su_distancia(con_reportes):
    respuesta = con_reportes.get("/reportes/cercanos", params={**CENTRO, "radio_metros": 1000})

    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert [r["categoria"] for r in cuerpo] == ["rojo", "verde"]
    assert cuerpo[0]["distancia_metros"] == pytest.approx(111, abs=1)


def test_filtra_por_categoria(con_reportes):
    respuesta = con_reportes.get("/reportes/cercanos", params={**CENTRO, "categoria": "verde"})

    assert [r["categoria"] for r in respuesta.json()] == ["verde"]


def test_pide_sesion(anonimo):
    assert anonimo.get("/reportes/cercanos", params=CENTRO).status_code == 401


@pytest.mark.parametrize("malo", [{"radio_metros": 100_000}, {"latitud": 200}, {"dias": 0}])
def test_parametros_fuera_de_rango_devuelven_422(cliente, malo):
    assert cliente.get("/reportes/cercanos", params={**CENTRO, **malo}).status_code == 422
