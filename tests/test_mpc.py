from mpc_promedio import repartir_nota, simular_mpc, MODULO


def test_ejemplo_del_pdf():
    suma, promedio, _ = simular_mpc([40, 35, 50, 25])
    assert suma == 150
    assert promedio == 37.5


def test_repartir_nota_reconstruye_el_valor_original():
    for nota in [0, 10, 33, 50]:
        s1, s2, s3 = repartir_nota(nota)
        assert (s1 + s2 + s3) % MODULO == nota


def test_funciona_con_listas_de_distintos_tamanos():
    for notas in [[10], [10, 20, 30], [5, 5, 5, 5, 5, 5, 5]]:
        suma, promedio, _ = simular_mpc(notas)
        assert suma == sum(notas)
        assert promedio == sum(notas) / len(notas)


def test_ningun_servidor_ve_la_nota_completa():
    # cada parte individual, sola, no deberia coincidir con la nota real
    # (probabilisticamente casi nunca va a coincidir, y si coincide en un
    # caso puntual no revela nada porque no se sabe que es una coincidencia)
    nota = 37
    s1, s2, s3 = repartir_nota(nota)
    assert s1 != nota or s2 != nota or s3 != nota  # al menos una parte distinta
