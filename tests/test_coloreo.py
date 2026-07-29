from coloreo import CURSOS, colorear_voraz, verificar_coloreo, agrupar_por_color


def test_grafo_tiene_minimo_10_vertices():
    assert len(CURSOS) >= 10


def test_coloreo_es_valido():
    colores = colorear_voraz(CURSOS)
    assert verificar_coloreo(CURSOS, colores)


def test_todos_los_cursos_quedan_coloreados():
    colores = colorear_voraz(CURSOS)
    assert set(colores.keys()) == set(CURSOS.keys())


def test_agrupar_por_color_no_pierde_cursos():
    colores = colorear_voraz(CURSOS)
    grupos = agrupar_por_color(colores)
    total_cursos_agrupados = sum(len(cursos) for cursos in grupos.values())
    assert total_cursos_agrupados == len(CURSOS)
