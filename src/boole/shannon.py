"""
Punto 9 - Entropia de Shannon

La entropia mide que tan "sorprendente" es en promedio un simbolo
del texto, no que tan largo es el texto. Un texto que repite mucho
el mismo caracter es facil de predecir (entropia baja). Un texto con
muchos simbolos distintos y parejos en frecuencia es dificil de
predecir (entropia alta).

    H = - suma( p_i * log2(p_i) )  para cada simbolo i
"""

import math
from collections import Counter


def calcular_frecuencias(texto):
    return Counter(texto)


def calcular_probabilidades(texto):
    frecuencias = calcular_frecuencias(texto)
    total = len(texto)
    return {simbolo: conteo / total for simbolo, conteo in frecuencias.items()}


def entropia_shannon(texto):
    if not texto:
        return 0.0
    probabilidades = calcular_probabilidades(texto)
    return -sum(p * math.log2(p) for p in probabilidades.values())


def comparar_textos(texto_a, texto_b, nombre_a="texto A", nombre_b="texto B"):
    h_a = entropia_shannon(texto_a)
    h_b = entropia_shannon(texto_b)

    print(f"{nombre_a}: {texto_a!r}")
    print(f"  entropia = {h_a:.4f} bits/simbolo")
    print(f"{nombre_b}: {texto_b!r}")
    print(f"  entropia = {h_b:.4f} bits/simbolo")

    if h_a > h_b:
        mayor = nombre_a
    elif h_b > h_a:
        mayor = nombre_b
    else:
        mayor = "ambos igual"

    print(f"Mayor entropia: {mayor}")
    return h_a, h_b


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        repetitivo = "AAAAAAAAAABAAAAAAAAAA"
        variado = "el examen de matematicas discretas fue dificil pero justo"
        comparar_textos(repetitivo, variado, "mensaje repetitivo", "mensaje variado")
        print("\n--- Extension: codigo de Huffman ---")
        import huffman
        frecuencias = calcular_frecuencias(variado)
        codigos = huffman.construir_codigo(frecuencias)
        longitud_promedio = huffman.longitud_promedio(frecuencias, codigos)
        print(f"Entropia del texto variado: {entropia_shannon(variado):.4f} bits/simbolo")
        print(f"Longitud promedio del codigo de Huffman: {longitud_promedio:.4f} bits/simbolo")
    else:
        texto = input("Texto para calcular entropia: ")
        h = entropia_shannon(texto)
        print(f"Entropia: {h:.4f} bits/simbolo")
        import huffman
        frecuencias = calcular_frecuencias(texto)
        codigos = huffman.construir_codigo(frecuencias)
        lp = huffman.longitud_promedio(frecuencias, codigos)
        print(f"Longitud promedio Huffman: {lp:.4f} bits/simbolo")
