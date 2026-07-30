"""
Punto 8 - Simplificacion booleana

Version pequena de Quine-McCluskey:
1. Cada minitermino se escribe en binario.
2. Dos terminos se combinan si difieren en exactamente un bit,
   ese bit se reemplaza por un guion (significa "no importa").
3. Se repite hasta que ya no se puede combinar mas. Lo que sobra
   son los implicantes primos.
4. Se eligen implicantes primos (de forma voraz) hasta cubrir
   todos los minterminos originales.

Al final se arma la expresion en suma de productos y se comprueba,
generando la tabla de verdad completa, que da lo mismo que la
funcion original.
"""

from itertools import product


def _combinar_terminos(t1, t2):
    """Combina dos terminos binarios si difieren en exactamente un bit."""
    diferencias = 0
    resultado = []
    for bit1, bit2 in zip(t1, t2):
        if bit1 != bit2:
            diferencias += 1
            if diferencias > 1:
                return None
            resultado.append("-")
        else:
            resultado.append(bit1)
    return "".join(resultado) if diferencias == 1 else None


def _encontrar_implicantes_primos(minterminos, num_variables):
    terminos = {format(m, f"0{num_variables}b"): {m} for m in minterminos}
    primos = {}

    while True:
        combinados = {}
        usados = set()
        claves = list(terminos.keys())

        for i in range(len(claves)):
            for j in range(i + 1, len(claves)):
                nuevo = _combinar_terminos(claves[i], claves[j])
                if nuevo is not None:
                    usados.add(claves[i])
                    usados.add(claves[j])
                    combinados[nuevo] = combinados.get(nuevo, set()) | terminos[claves[i]] | terminos[claves[j]]

        for termino in terminos:
            if termino not in usados:
                primos[termino] = primos.get(termino, set()) | terminos[termino]

        if not combinados:
            break
        terminos = combinados

    return primos


def _seleccionar_cobertura(primos, minterminos):
    """Selecciona implicantes primos (voraz) hasta cubrir todos los minterminos."""
    por_cubrir = set(minterminos)
    disponibles = dict(primos)
    seleccionados = []

    while por_cubrir:
        mejor = max(disponibles, key=lambda t: len(disponibles[t] & por_cubrir))
        seleccionados.append(mejor)
        por_cubrir -= disponibles[mejor]
        del disponibles[mejor]

    return seleccionados


def _patron_a_texto(patron, variables):
    literales = []
    for bit, var in zip(patron, variables):
        if bit == "1":
            literales.append(var)
        elif bit == "0":
            literales.append(f"not {var}")
    return " and ".join(literales) if literales else "True"


def simplificar(minterminos, num_variables, variables=("A", "B", "C", "D")):
    variables = list(variables[:num_variables])
    primos = _encontrar_implicantes_primos(minterminos, num_variables)
    seleccion = _seleccionar_cobertura(primos, minterminos)

    terminos_texto = [_patron_a_texto(p, variables) for p in seleccion]
    if len(terminos_texto) == 1:
        expresion = terminos_texto[0]
    else:
        expresion = " or ".join(f"({t})" for t in terminos_texto)

    return expresion, variables


def _evaluar_expresion(expresion, variables, valores):
    contexto = dict(zip(variables, valores))
    return eval(expresion, {"__builtins__": {}}, contexto)


def misma_tabla_de_verdad(minterminos_originales, expresion_simplificada, num_variables, variables):
    """Compara la tabla de verdad de los minterminos contra la expresion simplificada."""
    for combinacion in product([False, True], repeat=num_variables):
        indice = int("".join(str(int(b)) for b in combinacion), 2)
        esperado = indice in minterminos_originales
        obtenido = _evaluar_expresion(expresion_simplificada, variables, combinacion)
        if esperado != obtenido:
            return False
    return True


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        minterminos = {1, 3, 5, 7}
        expresion, variables = simplificar(minterminos, 3)
        print(f"Minterminos: {sorted(minterminos)} (3 variables: {variables})")
        print(f"Expresion simplificada: {expresion}")
        coincide = misma_tabla_de_verdad(minterminos, expresion, 3, variables)
        print(f"Coincide con la tabla de verdad original: {coincide}")
        assert coincide
        print("\nSegundo caso, con 4 variables, minterminos {0, 2, 8, 10}:")
        minterminos_2 = {0, 2, 8, 10}
        expresion_2, variables_2 = simplificar(minterminos_2, 4)
        print(f"Expresion simplificada: {expresion_2}")
        coincide_2 = misma_tabla_de_verdad(minterminos_2, expresion_2, 4, variables_2)
        print(f"Coincide con la tabla de verdad original: {coincide_2}")
        assert coincide_2
    else:
        mins = {int(x) for x in input("Minterminos separados por espacio: ").split()}
        nv = int(input("Numero de variables: "))
        expresion, variables = simplificar(mins, nv)
        print(f"Expresion simplificada: {expresion}")
        coincide = misma_tabla_de_verdad(mins, expresion, nv, variables)
        print(f"Coincide con la tabla de verdad original: {coincide}")
