from collections import Counter

from app.reportes.domain.categoria import Categoria
from scripts.seed_reportes import AUTOR_SEED, ZONAS, generar_reportes


def test_genera_30_reportes_con_la_cantidad_por_color():
    reportes = generar_reportes()

    assert len(reportes) == 30
    assert Counter(r.categoria for r in reportes) == {
        Categoria.ROJO: 12,
        Categoria.AMARILLO: 9,
        Categoria.VERDE: 5,
        Categoria.GRIS: 4,
    }


def test_todos_tienen_el_autor_de_prueba():
    assert {r.autor_id for r in generar_reportes()} == {AUTOR_SEED}


def test_todos_quedan_cerca_de_alguna_zona():
    for reporte in generar_reportes():
        distancia = min(reporte.coordenada.distancia_metros(z.centro) for z in ZONAS)
        assert distancia <= max(z.radio_metros for z in ZONAS) + 1


def test_la_misma_semilla_da_los_mismos_puntos():
    primeros = [r.coordenada for r in generar_reportes()]
    segundos = [r.coordenada for r in generar_reportes()]

    assert primeros == segundos
