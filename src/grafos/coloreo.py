"""
Punto 6 - Coloreo de grafos (horarios de examenes)

Cada vertice es un curso de un semestre tipico de sistemas en la
UNAL. Hay una arista entre dos cursos si comparten estudiantes (en
la practica, cursos que suelen verse juntos en el mismo semestre).
Cada color = una franja horaria distinta para el examen.

Se usa un algoritmo voraz (greedy): se recorren los vertices en
orden y a cada uno se le asigna el color mas pequeno que ningun
vecino ya tenga. No es optimo siempre, pero siempre da una
asignacion valida.
"""

CURSOS = {
    "MatematicasDiscretas": ["Programacion", "AlgebraLineal", "CalculoDiferencial"],
    "Programacion": ["MatematicasDiscretas", "EstructurasDatos", "CalculoDiferencial"],
    "EstructurasDatos": ["Programacion", "AlgebraLineal"],
    "AlgebraLineal": ["MatematicasDiscretas", "EstructurasDatos", "FisicaMecanica"],
    "CalculoDiferencial": ["MatematicasDiscretas", "Programacion", "FisicaMecanica"],
    "FisicaMecanica": ["AlgebraLineal", "CalculoDiferencial", "CatedraInstitucional"],
    "CatedraInstitucional": ["FisicaMecanica", "Ingles1"],
    "Ingles1": ["CatedraInstitucional", "Circuitos"],
    "Circuitos": ["Ingles1", "Probabilidad"],
    "Probabilidad": ["Circuitos", "EstructurasDatos"],
}


def colorear_voraz(grafo):
    """
    Asigna un color (numero entero desde 0) a cada vertice, evitando
    que dos vecinos compartan color. Recorre los vertices en el orden
    en que aparecen en el diccionario.
    """
    colores = {}

    for curso in grafo:
        colores_vecinos = {colores[vecino] for vecino in grafo[curso] if vecino in colores}

        color = 0
        while color in colores_vecinos:
            color += 1

        colores[curso] = color

    return colores


def verificar_coloreo(grafo, colores):
    """Revisa que ningun par de vertices adyacentes tenga el mismo color."""
    for curso, vecinos in grafo.items():
        for vecino in vecinos:
            if colores[curso] == colores[vecino]:
                return False
    return True


def agrupar_por_color(colores):
    grupos = {}
    for curso, color in colores.items():
        grupos.setdefault(color, []).append(curso)
    return grupos


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        colores = colorear_voraz(CURSOS)
        grupos = agrupar_por_color(colores)
        print(f"Numero de franjas horarias (colores) usadas: {len(grupos)}\n")
        for franja, cursos in sorted(grupos.items()):
            print(f"Franja {franja}: {', '.join(cursos)}")
        assert verificar_coloreo(CURSOS, colores)
        print("\nVerificacion: coloreo valido.")
    else:
        print("Curso fijo (no se pueden agregar nuevos sin modificar el codigo)")
        print("Ejecute con --ejemplo para ver los cursos predefinidos")
