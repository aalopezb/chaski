import pytest

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.errores import CategoriaInvalida


def test_hay_exactamente_cuatro_categorias():
    assert [c.value for c in Categoria] == ["rojo", "amarillo", "verde", "gris"]


@pytest.mark.parametrize("texto", ["rojo", "ROJO", "  Rojo "])
def test_desde_texto_acepta_mayusculas_y_espacios(texto):
    assert Categoria.desde_texto(texto) is Categoria.ROJO


def test_desde_texto_rechaza_una_categoria_que_no_existe():
    with pytest.raises(CategoriaInvalida):
        Categoria.desde_texto("azul")


def test_solo_rojo_es_incidente():
    assert Categoria.ROJO.es_incidente
    assert not any(c.es_incidente for c in Categoria if c is not Categoria.ROJO)


def test_cada_categoria_tiene_nombre_y_descripcion():
    for categoria in Categoria:
        assert categoria.nombre
        assert categoria.descripcion
