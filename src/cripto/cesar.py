"""
Punto 1 - Cifrado Cesar

La idea es simple: cada letra se corre k posiciones en el alfabeto.
Cifrar y descifrar son la misma operacion pero con el desplazamiento
contrario, porque la suma modulo 26 tiene inverso (restar lo mismo).

Todo lo que no sea letra A-Z (espacios, numeros, signos) se deja igual,
asi el mensaje se sigue leyendo con su formato original.
"""

ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
TAM_ALFABETO = len(ALFABETO)


def _mover_letra(letra, k):
    """Desplaza una sola letra k posiciones, conservando mayus/minus."""
    if letra.isupper():
        base = ord("A")
    elif letra.islower():
        base = ord("a")
    else:
        return letra  # numeros, espacios, signos de puntuacion, etc.

    posicion = ord(letra.upper()) - ord("A")
    nueva_posicion = (posicion + k) % TAM_ALFABETO
    return chr(base + nueva_posicion) if letra.isupper() else chr(ord("a") + nueva_posicion)


def cifrar(texto, k):
    k = k % TAM_ALFABETO
    return "".join(_mover_letra(c, k) for c in texto)


def descifrar(texto, k):
    # descifrar es cifrar con el desplazamiento contrario
    return cifrar(texto, -k)


def fuerza_bruta(texto_cifrado):
    """
    Cuando no se conoce k, se prueban los 26 posibles desplazamientos.
    Devuelve un diccionario {k: texto_resultante} para que el usuario
    revise cual de las 26 opciones tiene sentido.
    """
    resultados = {}
    for k in range(TAM_ALFABETO):
        resultados[k] = descifrar(texto_cifrado, k)
    return resultados


if __name__ == "__main__":
    import sys

    if "--ejemplo" in sys.argv:
        mensaje = "NOS VEMOS EN LA 26 A LAS 3PM"
        k = 7
        cifrado = cifrar(mensaje, k)
        print(f"Mensaje original : {mensaje}")
        print(f"Cifrado (k={k})   : {cifrado}")
        print(f"Descifrado        : {descifrar(cifrado, k)}")
        print("\nSimulando un mensaje interceptado sin conocer k:")
        interceptado = cifrar("REUNION EN EDIFICIO 453 A LAS 6", 11)
        print(f"Texto interceptado: {interceptado}")
        print("Probando los 26 desplazamientos posibles:\n")
        for despl, posible in fuerza_bruta(interceptado).items():
            print(f"  k={despl:2d} -> {posible}")
    else:
        texto = input("Texto a cifrar: ")
        k = int(input("Desplazamiento k: "))
        cifrado = cifrar(texto, k)
        print(f"Cifrado: {cifrado}")
        print(f"Descifrado: {descifrar(cifrado, k)}")
