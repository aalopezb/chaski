"""Crear reportes con una sesión real."""

from uuid import UUID

import pytest

from app.reportes.infrastructure.repositorio_sqlalchemy import RepositorioDeReportesSQLAlchemy

pytestmark = pytest.mark.db

REPORTE = {
    "categoria": "amarillo",
    "latitud": -0.2001,
    "longitud": -78.5035,
    "descripcion": "  Poca   iluminación en la vereda ",
}


def test_un_estudiante_verificado_puede_reportar(api, db, iniciar_sesion):
    sesion = iniciar_sesion("reporta@uce.edu.ec")
    yo = api.get("/auth/yo", headers=sesion).json()

    respuesta = api.post("/reportes", json=REPORTE, headers=sesion)

    assert respuesta.status_code == 201
    guardado = RepositorioDeReportesSQLAlchemy(db).obtener(UUID(respuesta.json()["id"]))
    assert str(guardado.autor_id) == yo["id"]
    assert guardado.descripcion == "Poca iluminación en la vereda"
    assert guardado.coordenada.latitud == pytest.approx(-0.2001)


@pytest.mark.parametrize("cabecera", [{}, {"Authorization": "Bearer inventado"}])
def test_sin_una_sesion_valida_no_se_puede_reportar(api, cabecera):
    assert api.post("/reportes", json=REPORTE, headers=cabecera).status_code == 401


@pytest.mark.parametrize(
    "malo",
    [
        {"categoria": "morado"},
        {"latitud": 91},
        {"longitud": "aquí"},
        {"descripcion": "x" * 281},
    ],
)
def test_un_reporte_invalido_devuelve_422(api, iniciar_sesion, malo):
    sesion = iniciar_sesion("reporta@uce.edu.ec")

    respuesta = api.post("/reportes", json={**REPORTE, **malo}, headers=sesion)

    assert respuesta.status_code == 422


def test_un_reporte_sin_descripcion_es_valido(api, iniciar_sesion):
    sesion = iniciar_sesion("reporta@uce.edu.ec")
    sin_descripcion = {k: v for k, v in REPORTE.items() if k != "descripcion"}

    respuesta = api.post("/reportes", json=sin_descripcion, headers=sesion)

    assert respuesta.status_code == 201
    assert respuesta.json()["descripcion"] is None
