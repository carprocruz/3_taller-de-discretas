import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for carpeta in ["cripto", "grafos", "boole", "cuantica"]:
    sys.path.insert(0, os.path.join(RAIZ, "src", carpeta))
