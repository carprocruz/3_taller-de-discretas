import math

from shannon import entropia_shannon, calcular_probabilidades
import huffman


def test_texto_de_un_solo_simbolo_tiene_entropia_cero():
    assert entropia_shannon("AAAAAAAA") == 0.0


def test_texto_repetitivo_tiene_menos_entropia_que_uno_variado():
    repetitivo = "AAAAAAAAAABAAAAAAAAAA"
    variado = "el examen de matematicas discretas fue dificil pero justo"
    assert entropia_shannon(repetitivo) < entropia_shannon(variado)


def test_probabilidades_suman_uno():
    probabilidades = calcular_probabilidades("matematicas discretas")
    assert math.isclose(sum(probabilidades.values()), 1.0)


def test_dos_simbolos_equiprobables_da_entropia_uno():
    # con exactamente 50%/50%, H = -(0.5*log2(0.5) + 0.5*log2(0.5)) = 1
    assert math.isclose(entropia_shannon("ABABABAB"), 1.0)


def test_huffman_longitud_promedio_no_es_menor_que_la_entropia():
    from collections import Counter

    texto = "abracadabra"
    frecuencias = Counter(texto)
    codigos = huffman.construir_codigo(frecuencias)
    longitud = huffman.longitud_promedio(frecuencias, codigos)
    h = entropia_shannon(texto)
    # el teorema de Shannon garantiza que Huffman nunca queda por debajo de H
    assert longitud >= h - 1e-9
