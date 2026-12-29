from uuid import uuid4

import pytest

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.errores import CategoriaInvalida, DescripcionInvalida
from app.reportes.domain.reporte import MAX_CARACTERES_DESCRIPCION, Reporte


def crear(**cambios) -> Reporte:
    datos = {
        "autor_id": uuid4(),
        "categoria": "rojo",
        "latitud": -0.2001,
        "longitud": -78.5035,
        "descripcion": "Robo de celular en la parada",
    }
    datos.update(cambios)
    return Reporte.crear(**datos)


def test_crear_un_reporte_valido():
    reporte = crear()

    assert reporte.categoria is Categoria.ROJO
    assert reporte.coordenada.latitud == -0.2001
    assert reporte.activo
    assert reporte.es_incidente
    assert reporte.creado_en.tzinfo is not None


def test_la_categoria_puede_venir_como_texto_o_enum():
    assert crear(categoria=Categoria.VERDE).categoria is Categoria.VERDE
    assert crear(categoria="Amarillo").categoria is Categoria.AMARILLO


def test_categoria_desconocida_lanza_error():
    with pytest.raises(CategoriaInvalida):
        crear(categoria="morado")


def test_la_descripcion_es_opcional():
    assert crear(descripcion=None).descripcion is None
    assert crear(descripcion="   ").descripcion is None


def test_la_descripcion_se_limpia_de_espacios_extra():
    assert crear(descripcion="  poca   luz  ").descripcion == "poca luz"


def test_descripcion_demasiado_larga_lanza_error():
    with pytest.raises(DescripcionInvalida):
        crear(descripcion="a" * (MAX_CARACTERES_DESCRIPCION + 1))


def test_dos_reportes_son_iguales_solo_si_tienen_el_mismo_id():
    a, b = crear(), crear()
    assert a != b
    assert a == a


def test_marcar_como_falso_lo_desactiva_y_guarda_quien_fue():
    reporte, moderador = crear(), uuid4()

    reporte.marcar_como_falso(moderador)

    assert reporte.es_falso
    assert not reporte.activo
    assert reporte.moderado_por == moderador


def test_marcarlo_dos_veces_conserva_al_primer_moderador():
    reporte, primero = crear(), uuid4()

    reporte.marcar_como_falso(primero)
    reporte.marcar_como_falso(uuid4())

    assert reporte.moderado_por == primero
