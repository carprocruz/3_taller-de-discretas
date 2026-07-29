"""
Punto 3 - MPC basico (suma secreta)

Simula 3 "servidores" que calculan la suma de varias notas sin que
ninguno vea las notas completas. Cada nota x se reparte en 3 partes
aleatorias que suman x modulo M:

    x = s1 + s2 + s3 (mod M)

s1 y s2 se escogen al azar, y s3 se calcula para que la suma cuadre.
Un servidor con una sola parte no puede saber cuanto vale x, porque
le faltan las otras dos.

Al final se suman las partes que tiene cada servidor y se juntan los
3 totales parciales para reconstruir la suma real.
"""

import random

MODULO = 1000003


def repartir_nota(nota, modulo=MODULO):
    """Divide una nota en 3 partes aleatorias que suman `nota` mod M."""
    s1 = random.randrange(modulo)
    s2 = random.randrange(modulo)
    s3 = (nota - s1 - s2) % modulo
    return s1, s2, s3


def simular_mpc(notas, modulo=MODULO):
    """
    Cada nota se reparte entre 3 servidores. Cada servidor solo
    acumula su parte de todas las notas, nunca ve la lista completa.
    """
    if any(n < 0 or n > 50 for n in notas):
        raise ValueError("Las notas deben estar entre 0 y 50")

    servidor_1 = 0
    servidor_2 = 0
    servidor_3 = 0

    for nota in notas:
        s1, s2, s3 = repartir_nota(nota, modulo)
        servidor_1 = (servidor_1 + s1) % modulo
        servidor_2 = (servidor_2 + s2) % modulo
        servidor_3 = (servidor_3 + s3) % modulo

    suma_total = (servidor_1 + servidor_2 + servidor_3) % modulo
    promedio = suma_total / len(notas)
    return suma_total, promedio, (servidor_1, servidor_2, servidor_3)


if __name__ == "__main__":
    # notas de un grupo de estudio ficticio, entre 0 y 50
    notas_grupo = [40, 35, 50, 25]
    suma, promedio, partes_servidores = simular_mpc(notas_grupo)

    print(f"Notas reales (solo para verificar, en la vida real nadie las junta): {notas_grupo}")
    print(f"Lo que ve cada servidor (no significa nada por si solo): {partes_servidores}")
    print(f"Suma reconstruida: {suma}")
    print(f"Promedio: {promedio}")

    assert suma == sum(notas_grupo)
    assert promedio == sum(notas_grupo) / len(notas_grupo)

    print("\nOtro grupo, ahora con 6 notas:")
    notas_grupo_2 = [10, 48, 33, 27, 15, 40]
    suma2, promedio2, _ = simular_mpc(notas_grupo_2)
    print(f"Suma: {suma2}, Promedio: {promedio2:.2f}")
    assert suma2 == sum(notas_grupo_2)
