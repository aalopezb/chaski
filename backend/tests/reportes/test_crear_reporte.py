from uuid import uuid4

import pytest

from app.reportes.application.crear_reporte import CrearReporte, DatosDeReporte
from app.reportes.domain.categoria import Categoria
from app.reportes.domain.errores import CategoriaInvalida, CoordenadaInvalida, DescripcionInvalida
from tests.reportes.fakes import RepositorioDeReportesEnMemoria


def datos(**cambios) -> DatosDeReporte:
    base = {
        "autor_id": uuid4(),
        "categoria": "rojo",
        "latitud": -0.2001,
        "longitud": -78.5035,
        "descripcion": "Robo de celular",
    }
    base.update(cambios)
    return DatosDeReporte(**base)


def test_crea_y_guarda_el_reporte():
    repositorio = RepositorioDeReportesEnMemoria()
    entrada = datos()

    reporte = CrearReporte(repositorio).ejecutar(entrada)

    assert repositorio.obtener(reporte.id) is reporte
    assert reporte.autor_id == entrada.autor_id
    assert reporte.categoria is Categoria.ROJO
    assert reporte.activo is True


def test_la_descripcion_es_opcional():
    reporte = CrearReporte(RepositorioDeReportesEnMemoria()).ejecutar(datos(descripcion=None))

    assert reporte.descripcion is None


@pytest.mark.parametrize(
    ("cambio", "error"),
    [
        ({"categoria": "morado"}, CategoriaInvalida),
        ({"latitud": 120.0}, CoordenadaInvalida),
        ({"descripcion": "x" * 281}, DescripcionInvalida),
    ],
)
def test_con_datos_invalidos_no_guarda_nada(cambio, error):
    repositorio = RepositorioDeReportesEnMemoria()

    with pytest.raises(error):
        CrearReporte(repositorio).ejecutar(datos(**cambio))

    assert repositorio.reportes == {}
