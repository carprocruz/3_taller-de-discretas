# Taller 3 - Programación discreta

Matemáticas Discretas I - Universidad Nacional de Colombia

## Integrantes

- CARLOS DANIEL ALBARRACIN CRUZ

## Descripción

Este repositorio contiene los 10 ejercicios del taller de programación discreta,
organizados en tres bloques: criptografía, grafos, y álgebra de Boole /
Shannon / computación cuántica.

La idea del taller no era copiar código de internet sino programar la
matemática detrás de cada problema, así que cada punto está pensado para
correrse solo (sin dependencias raras) y para que cualquiera pueda revisar
qué hace y por qué funciona. Donde tenía sentido, usé un ejemplo propio en
vez del ejemplo del enunciado (por ejemplo el grafo de Dijkstra son lugares
del campus de la sede Bogotá, y los cursos del coloreo son los que uno ve en
un semestre típico de sistemas), para no repetir exactamente los mismos
datos que otros compañeros.

## Lenguaje usado

Python 3.10+. Solo se usan librerías externas en dos puntos:

- `numpy`, para el álgebra de vectores/matrices del simulador de qubit (punto 10).
- `pytest`, para correr las pruebas.

Todo lo demás (Dijkstra, RSA, Quine-McCluskey, Huffman, etc.) está
implementado desde cero, sin librerías que resuelvan el problema por uno.

## Cómo correr el proyecto

1. Clonar el repositorio.
2. Crear un entorno virtual (opcional pero recomendado):
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Instalar dependencias:
   ```
   pip install -r requirements.txt
   ```
4. Cada ejercicio se puede correr directamente como script, desde la carpeta
   donde está el archivo (porque algunos puntos importan a otros del mismo
   bloque, como el punto 5 que reutiliza el grafo del punto 4):
   ```
   cd src/cripto && python3 cesar.py
   cd src/grafos && python3 dijkstra.py
   cd src/boole && python3 tablas_verdad.py
   cd src/cuantica && python3 qubit_sim.py
   ```
   Cada script imprime en consola los casos de prueba obligatorios del
   enunciado más algún caso adicional propio.
5. Para correr todas las pruebas de una vez:
   ```
   python3 -m pytest tests/ -v
   ```

## Estructura del repositorio

```
taller3/
├── README.md
├── requirements.txt
├── src/
│   ├── cripto/
│   │   ├── cesar.py            (punto 1: cifrado César)
│   │   ├── rsa_juguete.py      (punto 2: RSA de juguete)
│   │   └── mpc_promedio.py     (punto 3: MPC básico)
│   ├── grafos/
│   │   ├── dijkstra.py         (punto 4: ruta más corta)
│   │   ├── cierre_estacion.py  (punto 5: cierre de un vértice)
│   │   └── coloreo.py          (punto 6: coloreo de grafos)
│   ├── boole/
│   │   ├── tablas_verdad.py    (punto 7: tablas de verdad)
│   │   ├── simplificacion.py   (punto 8: simplificación booleana)
│   │   ├── shannon.py          (punto 9: entropía de Shannon)
│   │   └── huffman.py          (extensión opcional del punto 9)
│   └── cuantica/
│       └── qubit_sim.py        (punto 10: simulador de un qubit)
├── tests/
│   └── (una prueba por ejercicio, con pytest)
└── docs/
    └── explicacion.md
```

## Lista de ejercicios desarrollados

| # | Ejercicio | Archivo |
|---|-----------|---------|
| 1 | Cifrado César | `src/cripto/cesar.py` |
| 2 | RSA de juguete | `src/cripto/rsa_juguete.py` |
| 3 | MPC básico (suma secreta) | `src/cripto/mpc_promedio.py` |
| 4 | Ruta más corta (Dijkstra) | `src/grafos/dijkstra.py` |
| 5 | Cierre de una estación | `src/grafos/cierre_estacion.py` |
| 6 | Coloreo de grafos | `src/grafos/coloreo.py` |
| 7 | Tablas de verdad | `src/boole/tablas_verdad.py` |
| 8 | Simplificación booleana | `src/boole/simplificacion.py` |
| 9 | Entropía de Shannon (+ Huffman opcional) | `src/boole/shannon.py`, `src/boole/huffman.py` |
| 10 | Simulador de un qubit | `src/cuantica/qubit_sim.py` |

Los 10 ejercicios están completos y funcionando, con sus pruebas en `tests/`.
