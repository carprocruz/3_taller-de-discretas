"""
Punto 2 - RSA de juguete

Version pequena de RSA solo para ver la matematica detras: aritmetica
modular, phi de Euler y el inverso modular. NO es seguro para uso real,
los primos son diminutos.

Pasos:
  n = p * q
  phi(n) = (p-1)(q-1)
  d = inverso de e modulo phi(n)   -> se saca con Euclides extendido
  cifrado:   C = M^e mod n
  descifrado: M = C^d mod n
"""


def euclides_extendido(a, b):
    """Devuelve (mcd, x, y) tal que a*x + b*y = mcd(a, b)."""
    if b == 0:
        return a, 1, 0
    mcd, x1, y1 = euclides_extendido(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return mcd, x, y


def inverso_modular(e, phi_n):
    mcd, x, _ = euclides_extendido(e, phi_n)
    if mcd != 1:
        raise ValueError(f"e={e} no tiene inverso modulo {phi_n} (mcd={mcd} != 1)")
    return x % phi_n


def generar_llaves(p, q, e):
    n = p * q
    phi_n = (p - 1) * (q - 1)

    if euclides_extendido(e, phi_n)[0] != 1:
        raise ValueError(f"e={e} no es valido: gcd(e, phi(n)) debe ser 1")

    d = inverso_modular(e, phi_n)
    return {"n": n, "phi_n": phi_n, "e": e, "d": d}


def cifrar(mensaje, e, n):
    return pow(mensaje, e, n)


def descifrar(cifrado, d, n):
    return pow(cifrado, d, n)


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        print("Caso obligatorio del taller (p=61, q=53, e=17, M=65):")
        llaves = generar_llaves(p=61, q=53, e=17)
        print(f"  n={llaves['n']}, phi(n)={llaves['phi_n']}, d={llaves['d']}")
        M = 65
        C = cifrar(M, llaves["e"], llaves["n"])
        M_recuperado = descifrar(C, llaves["d"], llaves["n"])
        print(f"  M={M} -> C={C} -> descifrado={M_recuperado}")
        assert M == M_recuperado
        print("\nSegundo caso con primos distintos:")
        llaves2 = generar_llaves(p=13, q=17, e=7)
        codigo_estudiante = 42
        C2 = cifrar(codigo_estudiante, llaves2["e"], llaves2["n"])
        M2 = descifrar(C2, llaves2["d"], llaves2["n"])
        print(f"  p=13, q=17, e=7 -> n={llaves2['n']}, d={llaves2['d']}")
        print(f"  M={codigo_estudiante} -> C={C2} -> descifrado={M2}")
        assert codigo_estudiante == M2
        print("\nProbando un e invalido (e=4, no es coprimo con phi):")
        try:
            generar_llaves(p=13, q=17, e=4)
        except ValueError as err:
            print(f"  Error esperado: {err}")
    else:
        p = int(input("Primo p: "))
        q = int(input("Primo q: "))
        e = int(input("Exponente e: "))
        llaves = generar_llaves(p, q, e)
        print(f"n={llaves['n']}, d={llaves['d']}")
        M = int(input("Mensaje M (numero): "))
        C = cifrar(M, llaves["e"], llaves["n"])
        print(f"Cifrado: {C}")
        print(f"Descifrado: {descifrar(C, llaves['d'], llaves['n'])}")
