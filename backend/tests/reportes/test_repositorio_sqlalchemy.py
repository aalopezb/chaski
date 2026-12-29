from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.reporte import Reporte
from app.reportes.infrastructure.repositorio_sqlalchemy import RepositorioDeReportesSQLAlchemy

pytestmark = pytest.mark.db


def nuevo_reporte(**cambios) -> Reporte:
    datos = {
        "autor_id": uuid4(),
        "categoria": "amarillo",
        "latitud": -0.2001,
        "longitud": -78.5035,
        "descripcion": "Poca iluminación",
    }
    datos.update(cambios)
    return Reporte.crear(**datos)


def test_guardar_y_obtener_un_reporte(db):
    repositorio = RepositorioDeReportesSQLAlchemy(db)
    reporte = nuevo_reporte()

    repositorio.guardar(reporte)
    db.expire_all()
    recuperado = repositorio.obtener(reporte.id)

    assert recuperado == reporte
    assert recuperado.categoria is Categoria.AMARILLO
    assert recuperado.coordenada.latitud == pytest.approx(-0.2001)
    assert recuperado.coordenada.longitud == pytest.approx(-78.5035)
    assert recuperado.descripcion == "Poca iluminación"


def test_obtener_un_id_que_no_existe_devuelve_none(db):
    assert RepositorioDeReportesSQLAlchemy(db).obtener(uuid4()) is None


def test_listar_activos_no_incluye_los_inactivos(db):
    repositorio = RepositorioDeReportesSQLAlchemy(db)
    activo = nuevo_reporte()
    inactivo = nuevo_reporte()
    inactivo.activo = False
    repositorio.guardar(activo)
    repositorio.guardar(inactivo)

    ids = {r.id for r in repositorio.listar_activos()}

    assert activo.id in ids
    assert inactivo.id not in ids


def test_postgis_calcula_la_distancia_en_metros(db):
    from sqlalchemy import text

    metros = db.execute(
        text(
            "SELECT ST_Distance("
            "ST_GeogFromText('POINT(-78.5035 -0.2001)'),"
            "ST_GeogFromText('POINT(-78.5035 -0.1992)'))"
        )
    ).scalar_one()

    assert 95 < metros < 105


# --- Búsqueda por cercanía (tarea 2.2) ---

# Un punto en medio del océano, para que los datos del seed no interfieran.
CENTRO = Coordenada(0.0, -30.0)
HACE_UN_MES = datetime.now(UTC) - timedelta(days=30)


def test_buscar_cercanos_respeta_el_radio_y_ordena_por_distancia(db):
    repositorio = RepositorioDeReportesSQLAlchemy(db)
    a_300_m = nuevo_reporte(latitud=0.0027, longitud=-30.0)
    a_100_m = nuevo_reporte(latitud=0.0009, longitud=-30.0)
    a_2_km = nuevo_reporte(latitud=0.018, longitud=-30.0)
    for reporte in (a_300_m, a_100_m, a_2_km):
        repositorio.guardar(reporte)

    cercanos = repositorio.buscar_cercanos(CENTRO, 1000, HACE_UN_MES)

    assert cercanos == [a_100_m, a_300_m]


def test_buscar_cercanos_filtra_categoria_fecha_e_inactivos(db):
    repositorio = RepositorioDeReportesSQLAlchemy(db)
    rojo = nuevo_reporte(latitud=0.0, longitud=-30.0, categoria="rojo")
    amarillo = nuevo_reporte(latitud=0.0, longitud=-30.0)
    antiguo = nuevo_reporte(latitud=0.0, longitud=-30.0, categoria="rojo")
    antiguo.creado_en = HACE_UN_MES - timedelta(days=1)
    inactivo = nuevo_reporte(latitud=0.0, longitud=-30.0, categoria="rojo")
    inactivo.activo = False
    for reporte in (rojo, amarillo, antiguo, inactivo):
        repositorio.guardar(reporte)

    assert repositorio.buscar_cercanos(CENTRO, 500, HACE_UN_MES, Categoria.ROJO) == [rojo]


# --- Moderación (tarea 2.4) ---


def test_un_reporte_falso_se_conserva_pero_no_sale_en_el_mapa(db):
    repositorio = RepositorioDeReportesSQLAlchemy(db)
    reporte, moderador = nuevo_reporte(latitud=0.0, longitud=-30.0), uuid4()
    repositorio.guardar(reporte)

    reporte.marcar_como_falso(moderador)
    repositorio.guardar(reporte)
    db.expire_all()

    assert repositorio.obtener(reporte.id).moderado_por == moderador
    assert repositorio.buscar_cercanos(CENTRO, 500, HACE_UN_MES) == []
