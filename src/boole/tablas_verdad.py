"""
Punto 7 - Tablas de verdad y circuitos logicos

Cada expresion se define como una funcion de Python que recibe los
valores booleanos A, B, C, D y devuelve el resultado. Con eso se
generan todas las combinaciones posibles (2^n filas) y se evalua
la funcion en cada una.

Una tabla de verdad es basicamente el "comportamiento" completo de
un circuito logico: cada fila es una combinacion de entradas posible
y cada compuerta (AND, OR, NOT, XOR) corresponde a una operacion
booleana de Python (and, or, not, !=).
"""

from itertools import product

EXPRESIONES = {
    "(A and B) or (not C)": lambda a, b, c, d=None: (a and b) or (not c),
    "(A xor B) and C": lambda a, b, c, d=None: (a != b) and c,
    "(A or B) and (not A or C)": lambda a, b, c, d=None: (a or b) and (not a or c),
}


def generar_tabla(funcion, num_variables=3):
    nombres = ["A", "B", "C", "D"][:num_variables]
    filas = []

    for combinacion in product([False, True], repeat=num_variables):
        resultado = funcion(*combinacion)
        filas.append((combinacion, resultado))

    return nombres, filas


def imprimir_tabla(nombre_expr, nombres, filas):
    print(f"\nExpresion: {nombre_expr}")
    encabezado = " | ".join(nombres) + " | resultado"
    print(encabezado)
    print("-" * len(encabezado))
    for combinacion, resultado in filas:
        valores = " | ".join(str(int(v)) for v in combinacion)
        print(f"{valores} |    {int(resultado)}")


def evaluar_en_punto(funcion, **valores):
    """Evalua la expresion en una entrada concreta, ej: evaluar_en_punto(f, a=True, b=False, c=True)"""
    return funcion(valores.get("a", False), valores.get("b", False), valores.get("c", False), valores.get("d", False))


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        for nombre_expr, funcion in EXPRESIONES.items():
            nombres, filas = generar_tabla(funcion, num_variables=3)
            imprimir_tabla(nombre_expr, nombres, filas)
        print("\nEvaluando (A xor B) and C en un punto concreto: A=True, B=False, C=True")
        resultado = evaluar_en_punto(EXPRESIONES["(A xor B) and C"], a=True, b=False, c=True)
        print(f"Resultado: {resultado}")
    else:
        print("Expresiones disponibles:")
        for i, nombre in enumerate(EXPRESIONES.keys()):
            print(f"  {i + 1}. {nombre}")
        sel = int(input("Seleccione expresion (numero): ")) - 1
        nombre = list(EXPRESIONES.keys())[sel]
        nombres, filas = generar_tabla(EXPRESIONES[nombre], num_variables=3)
        imprimir_tabla(nombre, nombres, filas)
