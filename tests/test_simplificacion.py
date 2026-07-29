from simplificacion import simplificar, misma_tabla_de_verdad


def test_caso_sugerido_del_pdf_minterminos_1_3_5_7():
    expresion, variables = simplificar({1, 3, 5, 7}, 3)
    # con estos minterminos, C siempre vale 1 sin importar A y B
    assert expresion.strip() == "C"


def test_expresion_simplificada_coincide_con_tabla_original():
    minterminos = {1, 3, 5, 7}
    expresion, variables = simplificar(minterminos, 3)
    assert misma_tabla_de_verdad(minterminos, expresion, 3, variables)


def test_funciona_con_4_variables():
    minterminos = {0, 2, 8, 10}
    expresion, variables = simplificar(minterminos, 4)
    assert misma_tabla_de_verdad(minterminos, expresion, 4, variables)
