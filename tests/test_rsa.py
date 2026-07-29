import pytest

from rsa_juguete import generar_llaves, cifrar, descifrar


def test_caso_obligatorio_del_pdf():
    llaves = generar_llaves(p=61, q=53, e=17)
    assert llaves["n"] == 3233
    assert llaves["phi_n"] == 3120
    assert llaves["d"] == 2753

    C = cifrar(65, llaves["e"], llaves["n"])
    assert C == 2790
    assert descifrar(C, llaves["d"], llaves["n"]) == 65


def test_cifrar_descifrar_es_identidad_con_otros_primos():
    llaves = generar_llaves(p=13, q=17, e=7)
    for mensaje in [5, 42, 100, 200]:
        cifrado = cifrar(mensaje, llaves["e"], llaves["n"])
        assert descifrar(cifrado, llaves["d"], llaves["n"]) == mensaje


def test_e_invalido_lanza_error():
    with pytest.raises(ValueError):
        generar_llaves(p=13, q=17, e=4)  # gcd(4, 192) != 1
