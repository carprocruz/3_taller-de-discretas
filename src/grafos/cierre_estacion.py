"""
Punto 5 - Cierre de una estacion

Reutiliza el grafo y el Dijkstra del punto 4. La idea es comparar las
rutas antes y despues de quitar un vertice (por ejemplo, si cierran
la Biblioteca por una obra) y ver que pares de lugares quedan mas
lejos o directamente incomunicados.
"""

import copy

from dijkstra import CAMPUS, dijkstra


def quitar_vertice(grafo, vertice):
    """Devuelve una copia del grafo sin ese vertice ni sus aristas."""
    nuevo_grafo = copy.deepcopy(grafo)
    nuevo_grafo.pop(vertice, None)
    for vecinos in nuevo_grafo.values():
        vecinos.pop(vertice, None)
    return nuevo_grafo


def comparar_impacto(grafo, pares, vertice_a_cerrar):
    grafo_sin_cierre = quitar_vertice(grafo, vertice_a_cerrar)

    filas = []
    for origen, destino in pares:
        dist_antes, _ = dijkstra(grafo, origen, destino)

        if origen == vertice_a_cerrar or destino == vertice_a_cerrar:
            # si el cierre afecta directamente al origen o destino, no aplica
            continue

        dist_despues, _ = dijkstra(grafo_sin_cierre, origen, destino)

        if dist_despues is None:
            estado = "DESCONECTADO"
            diferencia = None
        elif dist_despues > dist_antes:
            estado = "AUMENTO"
            diferencia = dist_despues - dist_antes
        else:
            estado = "SIN CAMBIO"
            diferencia = 0

        filas.append((origen, destino, dist_antes, dist_despues, diferencia, estado))

    return filas


def imprimir_tabla(filas):
    print(f"{'origen':<12}{'destino':<12}{'antes':<8}{'despues':<10}{'dif':<6}estado")
    for origen, destino, antes, despues, dif, estado in filas:
        despues_str = str(despues) if despues is not None else "-"
        dif_str = str(dif) if dif is not None else "-"
        print(f"{origen:<12}{destino:<12}{antes:<8}{despues_str:<10}{dif_str:<6}{estado}")


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        pares_a_probar = [
            ("Porteria26", "Coliseo"),
            ("Porteria45", "Odontologia"),
            ("Ancizar", "FacDerecho"),
            ("IngSistemas", "Residencias"),
            ("Porteria26", "Odontologia"),
        ]
        vertice_cerrado = "Biblioteca"
        print(f"Simulando el cierre de: {vertice_cerrado}\n")
        filas = comparar_impacto(CAMPUS, pares_a_probar, vertice_cerrado)
        imprimir_tabla(filas)
    else:
        vertice = input("Vertice a cerrar: ")
        print(f"Analizando impacto de cerrar: {vertice}")
        todos = list(CAMPUS.keys())
        pares = []
        for i in range(len(todos)):
            for j in range(i + 1, len(todos)):
                if todos[i] != vertice and todos[j] != vertice:
                    pares.append((todos[i], todos[j]))
        filas = comparar_impacto(CAMPUS, pares[:5], vertice)
        imprimir_tabla(filas)
