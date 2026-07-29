from tablas_verdad import EXPRESIONES, generar_tabla, evaluar_en_punto


def test_tabla_tiene_2_elevado_n_filas():
    for funcion in EXPRESIONES.values():
        _, filas = generar_tabla(funcion, num_variables=3)
        assert len(filas) == 8  # 2^3


def test_expresion_and_or_not():
    funcion = EXPRESIONES["(A and B) or (not C)"]
    assert funcion(True, True, False) is True
    assert funcion(False, False, True) is False
    assert funcion(False, False, False) is True  # not C es True


def test_expresion_con_xor():
    funcion = EXPRESIONES["(A xor B) and C"]
    assert funcion(True, False, True) is True
    assert funcion(True, True, True) is False  # A xor B es False


def test_evaluar_en_punto_concreto():
    funcion = EXPRESIONES["(A xor B) and C"]
    resultado = evaluar_en_punto(funcion, a=True, b=False, c=True)
    assert resultado is True
