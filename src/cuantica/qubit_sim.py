"""
Punto 10 - Simulador de un qubit

Un qubit se representa como un vector columna [alfa, beta], donde
|alfa|^2 es la probabilidad de medir 0 y |beta|^2 es la probabilidad
de medir 1. Aplicar una compuerta es multiplicar la matriz de la
compuerta por el vector de estado.

No hay hardware cuantico real aqui, solo algebra lineal con numeros
complejos y despues un muestreo aleatorio para simular las
mediciones (por eso las frecuencias observadas no dan exactamente
iguales a la probabilidad teorica, solo se acercan).
"""

import random
import cmath

import numpy as np

ESTADO_0 = np.array([1, 0], dtype=complex)
ESTADO_1 = np.array([0, 1], dtype=complex)

X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)


def aplicar_compuerta(compuerta, estado):
    return compuerta @ estado


def probabilidades(estado):
    p0 = abs(estado[0]) ** 2
    p1 = abs(estado[1]) ** 2
    return p0, p1


def medir_una_vez(estado):
    p0, _ = probabilidades(estado)
    return 0 if random.random() < p0 else 1


def simular_mediciones(estado, num_mediciones=1000):
    resultados = [medir_una_vez(estado) for _ in range(num_mediciones)]
    ceros = resultados.count(0)
    unos = resultados.count(1)
    return {"0": ceros / num_mediciones, "1": unos / num_mediciones}


def _formatear_estado(estado):
    return f"[{estado[0]:.3f}, {estado[1]:.3f}]"


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        print("Caso 1: X|0> deberia dar |1>")
        estado = aplicar_compuerta(X, ESTADO_0)
        print(f"  Estado resultante: {_formatear_estado(estado)}")
        p0, p1 = probabilidades(estado)
        print(f"  Probabilidades: P(0)={p0:.3f}, P(1)={p1:.3f}")
        assert cmath.isclose(p1, 1.0, abs_tol=1e-9)
        print("\nCaso 2: H|0> deberia dar cerca de 50%/50%")
        estado = aplicar_compuerta(H, ESTADO_0)
        p0, p1 = probabilidades(estado)
        print(f"  Estado resultante: {_formatear_estado(estado)}")
        print(f"  Probabilidades teoricas: P(0)={p0:.3f}, P(1)={p1:.3f}")
        frecuencias = simular_mediciones(estado, num_mediciones=1000)
        print(f"  Frecuencias observadas en 1000 mediciones: {frecuencias}")
        print("\nCaso 3: H(H|0>) deberia devolver |0>")
        estado_hh = aplicar_compuerta(H, aplicar_compuerta(H, ESTADO_0))
        print(f"  Estado resultante: {_formatear_estado(estado_hh)}")
        p0_hh, p1_hh = probabilidades(estado_hh)
        print(f"  Probabilidades: P(0)={p0_hh:.6f}, P(1)={p1_hh:.6f}")
        assert cmath.isclose(p0_hh, 1.0, abs_tol=1e-9)
        print("\nExtra: aplicando Z sobre H|0>")
        estado_hz = aplicar_compuerta(Z, aplicar_compuerta(H, ESTADO_0))
        print(f"  Estado resultante: {_formatear_estado(estado_hz)}")
    else:
        print("Compuertas: X, Z, H")
        comp = input("Compuerta a aplicar: ").strip().upper()
        compuertas = {"X": X, "Z": Z, "H": H}
        if comp in compuertas:
            estado = aplicar_compuerta(compuertas[comp], ESTADO_0)
            print(f"Estado: {_formatear_estado(estado)}")
            p0, p1 = probabilidades(estado)
            print(f"P(0)={p0:.3f}, P(1)={p1:.3f}")
        else:
            print("Compuerta no valida")
