"""
Punto 4 - Ruta mas corta (Dijkstra)

El grafo de prueba son puntos del campus de la UNAL sede Bogota,
con el peso en minutos caminando aproximados entre cada par de
lugares. No son distancias reales, son solo para tener un grafo
con sentido y no una lista de letras sueltas.

Dijkstra funciona porque los pesos son siempre positivos: una vez
un vertice se "cierra" con su distancia minima, ya no hay forma de
mejorarla despues, porque sumar mas aristas solo puede aumentar el
camino, nunca reducirlo.
"""

import heapq

# grafo no dirigido: cada arista se guarda en ambos sentidos
CAMPUS = {
    "Porteria26": {"Biblioteca": 6, "Ancizar": 4},
    "Porteria45": {"FacDerecho": 5, "Residencias": 7},
    "Biblioteca": {"Porteria26": 6, "IngSistemas": 3, "Ancizar": 2, "Odontologia": 5},
    "Ancizar": {"Porteria26": 4, "Biblioteca": 2, "FacCiencias": 5},
    "IngSistemas": {"Biblioteca": 3, "FacCiencias": 4, "Coliseo": 8},
    "FacCiencias": {"Ancizar": 5, "IngSistemas": 4, "FacDerecho": 6, "Odontologia": 7},
    "FacDerecho": {"Porteria45": 5, "FacCiencias": 6, "Residencias": 3},
    "Residencias": {"Porteria45": 7, "FacDerecho": 3, "Coliseo": 5},
    "Coliseo": {"IngSistemas": 8, "Residencias": 5},
    "Odontologia": {"Biblioteca": 5, "FacCiencias": 7},
}


def dijkstra(grafo, origen, destino):
    """
    Devuelve (distancia_total, ruta) usando un heap como cola de
    prioridad. Si el destino no es alcanzable devuelve (None, None).
    """
    if origen not in grafo or destino not in grafo:
        print(f"Error: '{origen}' o '{destino}' no existen en el grafo")
        return None, None

    distancias = {v: float("inf") for v in grafo}
    distancias[origen] = 0
    padres = {v: None for v in grafo}
    visitados = set()

    cola = [(0, origen)]
    while cola:
        dist_actual, actual = heapq.heappop(cola)

        if actual in visitados:
            continue
        visitados.add(actual)

        if actual == destino:
            break

        for vecino, peso in grafo[actual].items():
            nueva_dist = dist_actual + peso
            if nueva_dist < distancias[vecino]:
                distancias[vecino] = nueva_dist
                padres[vecino] = actual
                heapq.heappush(cola, (nueva_dist, vecino))

    if distancias[destino] == float("inf"):
        return None, None

    # reconstruir la ruta siguiendo los padres desde el destino
    ruta = []
    nodo = destino
    while nodo is not None:
        ruta.append(nodo)
        nodo = padres[nodo]
    ruta.reverse()

    return distancias[destino], ruta


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        pruebas = [
            ("Porteria26", "Coliseo"),
            ("Porteria45", "Odontologia"),
            ("Ancizar", "Residencias"),
        ]
        for origen, destino in pruebas:
            distancia, ruta = dijkstra(CAMPUS, origen, destino)
            print(f"{origen} -> {destino}: {distancia} min, ruta: {' -> '.join(ruta)}")
    else:
        print("Lugares disponibles:", ", ".join(CAMPUS.keys()))
        origen = input("Origen: ")
        destino = input("Destino: ")
        distancia, ruta = dijkstra(CAMPUS, origen, destino)
        if distancia is None:
            print("No hay ruta disponible")
        else:
            print(f"Distancia: {distancia} min")
            print(f"Ruta: {' -> '.join(ruta)}")
