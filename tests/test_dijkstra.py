from dijkstra import CAMPUS, dijkstra


def test_grafo_tiene_el_tamano_minimo_pedido():
    num_vertices = len(CAMPUS)
    num_aristas = sum(len(vecinos) for vecinos in CAMPUS.values()) // 2
    assert num_vertices >= 8
    assert num_aristas >= 12


def test_distancia_a_si_mismo_es_cero():
    distancia, ruta = dijkstra(CAMPUS, "Biblioteca", "Biblioteca")
    assert distancia == 0
    assert ruta == ["Biblioteca"]


def test_ruta_directa_coincide_con_el_peso_de_la_arista():
    distancia, ruta = dijkstra(CAMPUS, "Porteria26", "Ancizar")
    assert distancia == 4
    assert ruta == ["Porteria26", "Ancizar"]


def test_ruta_mas_larga_usa_un_camino_intermedio():
    distancia, ruta = dijkstra(CAMPUS, "Porteria26", "Coliseo")
    # no hay arista directa, debe pasar por otros vertices
    assert len(ruta) > 2
    assert ruta[0] == "Porteria26"
    assert ruta[-1] == "Coliseo"
    assert distancia > 0
