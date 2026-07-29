from cesar import cifrar, descifrar, fuerza_bruta


def test_cifrar_ejemplo_del_pdf():
    assert cifrar("HOLA UNAL", 3) == "KROD XQDO"


def test_cifrar_y_descifrar_son_inversos():
    original = "REUNION A LAS 3PM EN EL 453"
    for k in [1, 5, 13, 25]:
        assert descifrar(cifrar(original, k), k) == original


def test_conserva_signos_y_numeros():
    texto = "Nota: 4.5/5.0!"
    cifrado = cifrar(texto, 10)
    # los caracteres que no son letras deben quedar identicos
    for original, resultado in zip(texto, cifrado):
        if not original.isalpha():
            assert original == resultado


def test_fuerza_bruta_encuentra_el_desplazamiento_correcto():
    original = "CODIGO SECRETO"
    k_real = 9
    cifrado = cifrar(original, k_real)
    opciones = fuerza_bruta(cifrado)
    assert opciones[k_real] == original
