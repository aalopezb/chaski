from uuid import uuid4

import pytest

from app.reportes.domain.categoria import Categoria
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
