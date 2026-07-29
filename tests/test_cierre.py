from dijkstra import CAMPUS
from cierre_estacion import quitar_vertice, comparar_impacto


def test_quitar_vertice_lo_elimina_de_todos_lados():
    grafo_reducido = quitar_vertice(CAMPUS, "Biblioteca")
    assert "Biblioteca" not in grafo_reducido
    for vecinos in grafo_reducido.values():
        assert "Biblioteca" not in vecinos


def test_grafo_original_no_se_modifica():
    quitar_vertice(CAMPUS, "Biblioteca")
    assert "Biblioteca" in CAMPUS  # el original debe seguir intacto


def test_al_menos_cinco_pares_se_pueden_comparar():
    pares = [
        ("Porteria26", "Coliseo"),
        ("Porteria45", "Odontologia"),
        ("Ancizar", "FacDerecho"),
        ("IngSistemas", "Residencias"),
        ("Porteria26", "Odontologia"),
    ]
    filas = comparar_impacto(CAMPUS, pares, "Biblioteca")
    assert len(filas) >= 5


def test_estados_posibles_son_validos():
    pares = [("Porteria26", "Coliseo"), ("Ancizar", "FacDerecho")]
    filas = comparar_impacto(CAMPUS, pares, "Biblioteca")
    for _, _, _, _, _, estado in filas:
        assert estado in {"AUMENTO", "SIN CAMBIO", "DESCONECTADO"}
