"""
Extension opcional del punto 9 - Codigo de Huffman

Arma un arbol binario donde los simbolos mas frecuentes quedan mas
cerca de la raiz (codigo mas corto) y los menos frecuentes quedan
mas lejos (codigo mas largo). Eso hace que, en promedio, el mensaje
codificado ocupe menos espacio que si todos los simbolos usaran el
mismo numero de bits.
"""

import heapq
from itertools import count


class Nodo:
    def __init__(self, simbolo, frecuencia, izquierda=None, derecha=None):
        self.simbolo = simbolo
        self.frecuencia = frecuencia
        self.izquierda = izquierda
        self.derecha = derecha

    def es_hoja(self):
        return self.izquierda is None and self.derecha is None


def construir_arbol(frecuencias):
    contador = count()  # para desempatar en el heap sin comparar Nodos entre si
    heap = [(frec, next(contador), Nodo(simbolo, frec)) for simbolo, frec in frecuencias.items()]
    heapq.heapify(heap)

    if len(heap) == 1:
        # caso raro: un solo simbolo distinto en el texto
        _, _, unico = heap[0]
        return Nodo(None, unico.frecuencia, unico, None)

    while len(heap) > 1:
        frec1, _, nodo1 = heapq.heappop(heap)
        frec2, _, nodo2 = heapq.heappop(heap)
        nuevo = Nodo(None, frec1 + frec2, nodo1, nodo2)
        heapq.heappush(heap, (nuevo.frecuencia, next(contador), nuevo))

    return heap[0][2]


def _recorrer(nodo, prefijo, codigos):
    if nodo.es_hoja():
        codigos[nodo.simbolo] = prefijo or "0"
        return
    _recorrer(nodo.izquierda, prefijo + "0", codigos)
    _recorrer(nodo.derecha, prefijo + "1", codigos)


def construir_codigo(frecuencias):
    raiz = construir_arbol(frecuencias)
    codigos = {}
    _recorrer(raiz, "", codigos)
    return codigos


def longitud_promedio(frecuencias, codigos):
    total = sum(frecuencias.values())
    return sum(frecuencias[s] * len(codigos[s]) for s in frecuencias) / total


if __name__ == "__main__":
    from collections import Counter

    texto = "abracadabra"
    frecuencias = Counter(texto)
    codigos = construir_codigo(frecuencias)

    print(f"Texto: {texto}")
    for simbolo, codigo in sorted(codigos.items()):
        print(f"  '{simbolo}': {codigo} (frecuencia {frecuencias[simbolo]})")

    print(f"Longitud promedio del codigo: {longitud_promedio(frecuencias, codigos):.4f} bits/simbolo")
