# Documento de explicación - Taller 3

Para cada punto respondo lo que pide el enunciado: qué problema resuelve,
qué idea matemática hay detrás, cómo se corre, qué pruebas hice y qué
limitaciones tiene.

**Nota sobre la ejecución.** Todos los scripts tienen dos modos:
- `python src/.../archivo.py` — modo interactivo, pide los datos al usuario
- `python src/.../archivo.py --ejemplo` — muestra los ejemplos del enunciado

---

## 1. Cifrado César

**Problema.** Cifrar y descifrar un mensaje corriendo cada letra k
posiciones en el alfabeto, y además "romper" un mensaje cuando no se
conoce k.

**Idea matemática.** Aritmética modular sobre el alfabeto (mod 26). Cifrar
es sumar k a la posición de cada letra, descifrar es restar k. Como es
suma módulo 26, restar k es lo mismo que sumar -k mod 26, por eso la
función `descifrar` simplemente llama a `cifrar` con el desplazamiento
negativo. La fuerza bruta funciona porque el espacio de llaves es
diminuto: solo hay 26 desplazamientos posibles, así que probarlos todos
no cuesta nada computacionalmente.

**Cómo se ejecuta.** `python src/cripto/cesar.py` desde la raíz del repositorio.

**Pruebas.** Cuatro pruebas con pytest: el ejemplo del pdf (HOLA UNAL,
k=3), que cifrar+descifrar con distintos k regresa el texto original, que
los signos/números no se tocan, y que la fuerza bruta sí encuentra el k
correcto entre las 26 opciones.

**Salida del programa:**
```
Mensaje original : NOS VEMOS EN LA 26 A LAS 3PM
Cifrado (k=7)   : UVZ CLTVZ LU SH 26 H SHZ 3WT
Descifrado        : NOS VEMOS EN LA 26 A LAS 3PM

Simulando un mensaje interceptado sin conocer k:
  ...
  k=11 -> REUNION EN EDIFICIO 453 A LAS 6
  ...
```

**Limitaciones.** Solo maneja el alfabeto latino sin la Ñ, como pedía el
enunciado. No detecta automáticamente cuál de las 26 opciones es la
correcta (eso lo tiene que decidir una persona leyendo), no hay ningún
análisis de frecuencias para hacerlo automático.

---

## 2. RSA de juguete

**Problema.** Generar un par de llaves RSA a partir de dos primos
pequeños y usarlas para cifrar y descifrar un número.

**Idea matemática.** Todo el punto es aritmética modular: n = p·q, φ(n)
cuenta cuántos números son coprimos con n, y el inverso modular d de e se
necesita porque cifrar es elevar a la e mod n, y para deshacer esa
operación hace falta un exponente d tal que e·d ≡ 1 (mod φ(n)). Ese
inverso se calcula con el algoritmo de Euclides extendido, que en vez de
solo dar el mcd también da los coeficientes de Bézout.

**Cómo se ejecuta.** `python src/cripto/rsa_juguete.py` desde la raíz del repositorio.

**Pruebas.** El caso obligatorio del enunciado (p=61, q=53, e=17), un
segundo caso con primos distintos para no repetir el mismo ejemplo del
pdf, y una prueba de que un `e` no coprimo con φ(n) lanza un error.

**Salida del programa:**
```
Caso obligatorio del taller (p=61, q=53, e=17, M=65):
  n=3233, phi(n)=3120, d=2753
  M=65 -> C=2790 -> descifrado=65

Segundo caso con primos distintos:
  p=13, q=17, e=7 -> n=221, d=55
  M=42 -> C=185 -> descifrado=42

Probando un e invalido (e=4, no es coprimo con phi):
  Error esperado: e=4 no es valido: gcd(e, phi(n)) debe ser 1
```

**Limitaciones.** Los primos son pequeñísimos comparados con RSA real (que
usa primos de cientos de dígitos), así que esto se puede romper solo
factorizando n a mano. Es una simulación educativa, no algo que se deba
usar para cifrar información real.

---

## 3. MPC básico

**Problema.** Calcular la suma y el promedio de varias notas sin que
ningún servidor individual vea la lista completa de notas.

**Idea matemática.** Secret sharing aditivo: una nota x se puede escribir
como x ≡ s1 + s2 + s3 (mod M) escogiendo s1 y s2 al azar y despejando s3.
Cada parte por separado es indistinguible de un número aleatorio (no dice
nada sobre x), pero si se suman las tres partes correspondientes a una
misma nota, se recupera exactamente x módulo M. Como la suma es lineal,
sumar las partes que le tocan a cada servidor y después sumar los tres
totales da la suma real de todas las notas.

**Cómo se ejecuta.** `python src/cripto/mpc_promedio.py` desde la raíz del repositorio.

**Pruebas.** El ejemplo del enunciado ([40, 35, 50, 25] → suma 150,
promedio 37.5), que repartir y volver a sumar una nota da la nota
original, que funciona con listas de distintos tamaños, y una prueba
simple de que las partes individuales no coinciden con la nota real.

**Salida del programa:**
```
Notas reales (solo para verificar, en la vida real nadie las junta): [40, 35, 50, 25]
Lo que ve cada servidor (no significa nada por si solo): (732295, 249443, 18415)
Suma reconstruida: 150
Promedio: 37.5

Otro grupo, ahora con 6 notas:
Suma: 173, Promedio: 28.83
```

**Limitaciones.** Es una simulación en un solo programa, en la vida real
los tres servidores estarían en máquinas distintas y nunca verían las
partes de los otros. Tampoco hay ninguna protección contra que un
servidor mienta sobre su total (eso ya sería un protocolo con
verificación, más complejo).

---

## 4. Ruta más corta (Dijkstra)

**Problema.** Encontrar la ruta más corta entre dos puntos de un grafo
ponderado.

**Idea matemática.** Dijkstra explora los vértices en orden de distancia
acumulada usando una cola de prioridad (un heap). Como todos los pesos
son positivos, una vez que un vértice sale del heap con su distancia
mínima ya no hay forma de mejorarla después: cualquier camino alternativo
tendría que pasar por aristas adicionales, y sumar pesos positivos solo
puede aumentar la distancia, nunca bajarla. Por eso el algoritmo puede
"cerrar" un vértice apenas lo saca del heap.

**Cómo se ejecuta.** `python src/grafos/dijkstra.py` desde la raíz del repositorio.

**Pruebas.** Que el grafo cumple el tamaño mínimo pedido (8 vértices, 12
aristas), que la distancia de un vértice a sí mismo es 0, que una ruta
directa coincide con el peso de esa arista, y que una ruta sin conexión
directa efectivamente pasa por vértices intermedios.

**Salida del programa:**
```
Porteria26 -> Coliseo: 17 min, ruta: Porteria26 -> Biblioteca -> IngSistemas -> Coliseo
Porteria45 -> Odontologia: 18 min, ruta: Porteria45 -> FacDerecho -> FacCiencias -> Odontologia
Ancizar -> Residencias: 14 min, ruta: Ancizar -> FacCiencias -> FacDerecho -> Residencias
```

**Limitaciones.** Solo funciona con pesos no negativos (si hubiera pesos
negativos, Dijkstra puede dar resultados incorrectos, ahí tocaría usar
Bellman-Ford). El grafo del campus es aproximado, los tiempos no salen de
mediciones reales.

---

## 5. Cierre de una estación

**Problema.** Medir qué tanto se afecta la red si se cierra un vértice
(en este caso, un edificio del campus).

**Idea matemática.** Es una comparación directa: se corre Dijkstra sobre
el grafo original y sobre una copia sin el vértice cerrado, y se compara
distancia contra distancia para cada par origen-destino. Si en el grafo
reducido ya no existe camino, Dijkstra devuelve infinito, y eso se
traduce como "desconectado" en la tabla de salida.

**Cómo se ejecuta.** `python src/grafos/cierre_estacion.py` desde la raíz
del repositorio (reutiliza el grafo y el Dijkstra del punto 4, por eso hace
`from dijkstra import ...`).

**Pruebas.** Que quitar un vértice lo elimina también de las listas de
adyacencia de los demás, que el grafo original no se modifica al hacer la
copia, que se pueden comparar al menos cinco pares como pide el
enunciado, y que los estados que devuelve son siempre uno de los tres
válidos.

**Salida del programa:**
```
Simulando el cierre de: Biblioteca

origen      destino     antes   despues   dif   estado
Porteria26  Coliseo     17      21        4     AUMENTO
Porteria45  Odontologia 18      18        0     SIN CAMBIO
Ancizar     FacDerecho  11      11        0     SIN CAMBIO
IngSistemas Residencias 13      13        0     SIN CAMBIO
Porteria26  Odontologia 11      16        5     AUMENTO
```

**Limitaciones.** Cerré la Biblioteca en el ejemplo porque es el vértice
con más conexiones, pero en este grafo en particular ningún par queda
desconectado del todo (solo aumenta la distancia), simplemente porque el
campus quedó bastante conectado. Con otro vértice o con un grafo menos
conectado sí se verían casos de "DESCONECTADO".

---

## 6. Coloreo de grafos

**Problema.** Asignar franjas horarias de examen a un grupo de cursos, de
forma que dos cursos con estudiantes en común nunca queden en la misma
franja.

**Idea matemática.** Coloreo de grafos: cada color es una franja horaria,
y el algoritmo voraz recorre los vértices en orden, asignando a cada uno
el color más pequeño que ninguno de sus vecinos ya tenga. Eso siempre da
una asignación válida (nunca dos vecinos con el mismo color), aunque no
necesariamente con el mínimo número de colores posible.

**Cómo se ejecuta.** `python src/grafos/coloreo.py` desde la raíz del repositorio.

**Pruebas.** Que el grafo tiene al menos 10 vértices, que el coloreo
resultante es válido (ningún vecino comparte color), que todos los
cursos quedan coloreados, y que agrupar por color no pierde ningún curso.

**Salida del programa:**
```
Numero de franjas horarias (colores) usadas: 3

Franja 0: MatematicasDiscretas, EstructurasDatos, FisicaMecanica, Ingles1
Franja 1: Programacion, AlgebraLineal, CatedraInstitucional, Circuitos
Franja 2: CalculoDiferencial, Probabilidad

Verificacion: no hay dos cursos con estudiantes en comun en la misma franja.
```

**Limitaciones.** El algoritmo voraz depende del orden en que se recorren
los vértices, así que con otro orden podría dar más o menos colores. No
garantiza el número cromático real del grafo (eso es un problema
NP-difícil en general), solo da una solución válida.

---

## 7. Tablas de verdad y circuitos lógicos

**Problema.** Generar la tabla de verdad completa de varias expresiones
booleanas y poder evaluarlas en un punto concreto.

**Idea matemática.** Cada expresión es una función booleana de n
variables, y su tabla de verdad tiene 2^n filas (todas las combinaciones
posibles de entrada). Cada compuerta lógica (AND, OR, NOT, XOR) tiene una
operación equivalente en Python: `and`, `or`, `not` y `!=` (para XOR entre
booleanos). Una tabla de verdad es justo la especificación completa de lo
que haría un circuito armado con esas compuertas.

**Cómo se ejecuta.** `python src/boole/tablas_verdad.py` desde la raíz del repositorio.

**Pruebas.** Que cada tabla tiene 2^3 = 8 filas, dos pruebas puntuales
sobre valores concretos de dos expresiones distintas, y una prueba de la
función `evaluar_en_punto`.

**Salida del programa:**
```
Expresion: (A and B) or (not C)
A | B | C | resultado
---------------------
0 | 0 | 0 |    1
0 | 0 | 1 |    0
0 | 1 | 0 |    1
0 | 1 | 1 |    0
1 | 0 | 0 |    1
1 | 0 | 1 |    0
1 | 1 | 0 |    1
1 | 1 | 1 |    1
```

**Limitaciones.** Las expresiones están escritas a mano como funciones
lambda, no hay un parser que lea una expresión en texto libre y la
convierta en función (eso sí se hace en el punto 8, para la
verificación).

---

## 8. Simplificación booleana

**Problema.** Dada una función booleana por sus minterminos, encontrar
una expresión equivalente más simple (suma de productos).

**Idea matemática.** Es una versión reducida de Quine-McCluskey: se parte
de los minterminos en binario, se combinan pares que difieren en
exactamente un bit (ese bit se vuelve "no importa", representado con un
guion), y se repite hasta que no se puede combinar más. Lo que sobra son
los implicantes primos. Después se seleccionan (de forma voraz, no
óptima) los implicantes que cubren todos los minterminos originales, y se
arma la expresión final. Al final se verifica generando la tabla de
verdad completa de la expresión simplificada y comparándola contra la
función original mintermino por mintermino.

**Cómo se ejecuta.** `python src/boole/simplificacion.py` desde la raíz del repositorio.

**Pruebas.** El caso sugerido del enunciado (minterminos {1,3,5,7} en 3
variables, que efectivamente se simplifica a `C`), que la expresión
simplificada coincide con la tabla de verdad original, y un caso extra
con 4 variables.

**Salida del programa:**
```
Minterminos: [1, 3, 5, 7] (3 variables: ['A', 'B', 'C'])
Expresion simplificada: C
Coincide con la tabla de verdad original: True

Segundo caso, con 4 variables, minterminos {0, 2, 8, 10}:
Expresion simplificada: not B and not D
Coincide con la tabla de verdad original: True
```

**Limitaciones.** La selección de implicantes primos es voraz, no
garantiza la cantidad mínima absoluta de términos en todos los casos (el
Quine-McCluskey completo usa una tabla de cobertura con back-tracking
para eso). Para este taller, con funciones de 3-4 variables, funciona
bien igual.

---

## 9. Entropía de Shannon

**Problema.** Medir qué tan predecible es un texto, comparando un mensaje
repetitivo contra uno variado.

**Idea matemática.** La entropía de Shannon, H = -Σ pᵢ·log₂(pᵢ), mide la
incertidumbre promedio por símbolo. Si un símbolo aparece casi siempre
(probabilidad cercana a 1), aporta poca información porque es fácil de
adivinar. Si todos los símbolos son igual de probables, la entropía es
máxima porque no hay forma de predecir el siguiente símbolo mejor que al
azar. Por eso el mensaje repetitivo (casi puras "A") da una entropía
mucho más baja que un párrafo con letras variadas.

**Cómo se ejecuta.** `python src/boole/shannon.py` desde la raíz del repositorio (usa
`huffman.py` de la misma carpeta para la extensión opcional).

**Pruebas.** Que un texto de un solo símbolo tiene entropía 0, que el
texto repetitivo da menos entropía que el variado, que las probabilidades
siempre suman 1, que dos símbolos equiprobables dan entropía exactamente
1, y que la longitud promedio del código de Huffman nunca queda por
debajo de la entropía (es el teorema de codificación sin ruido de
Shannon).

**Salida del programa:**
```
mensaje repetitivo: 'AAAAAAAAAABAAAAAAAAAA'
  entropia = 0.2762 bits/simbolo
mensaje variado: 'el examen de matematicas discretas fue dificil pero justo'
  entropia = 3.8770 bits/simbolo
Mayor entropia: mensaje variado

--- Extension: codigo de Huffman ---
Entropia del texto variado: 3.8770 bits/simbolo
Longitud promedio del codigo de Huffman: 3.9123 bits/simbolo
```

**Limitaciones.** La entropía se calcula tratando cada símbolo como
independiente del anterior (entropía de orden 0), no tiene en cuenta que
en un idioma real unas letras suelen seguir a otras (por ejemplo "q"
casi siempre va seguida de "u"). Un modelo de orden mayor daría una
entropía más baja y más realista para texto en español.

---

## 10. Simulador de un qubit

**Problema.** Simular el estado de un solo qubit, aplicar las compuertas
X, Z y H, y "medir" el resultado muchas veces.

**Idea matemática.** Un qubit se representa como un vector [α, β] con
|α|² + |β|² = 1, donde |α|² es la probabilidad de medir 0 y |β|² la
probabilidad de medir 1. Aplicar una compuerta es multiplicar la matriz
de la compuerta por ese vector. H es especial porque lleva el estado
básico |0⟩ a una superposición con 50%/50% de probabilidad, y aplicarla
dos veces seguidas regresa al estado original (H es su propia inversa).
La medición se simula generando un número aleatorio y comparándolo contra
la probabilidad teórica de medir 0.

**Cómo se ejecuta.** `python src/cuantica/qubit_sim.py` desde la raíz del repositorio.

**Pruebas.** Los tres casos obligatorios del enunciado (X|0⟩=|1⟩, H|0⟩ da
~50%/50%, HH|0⟩=|0⟩) y una prueba de que las frecuencias simuladas en
2000 mediciones quedan razonablemente cerca de la probabilidad teórica.

**Salida del programa:**
```
Caso 1: X|0> deberia dar |1>
  Estado resultante: [0.000+0.000j, 1.000+0.000j]
  Probabilidades: P(0)=0.000, P(1)=1.000

Caso 2: H|0> deberia dar cerca de 50%/50%
  Estado resultante: [0.707+0.000j, 0.707+0.000j]
  Probabilidades teoricas: P(0)=0.500, P(1)=0.500
  Frecuencias observadas en 1000 mediciones: {'0': 0.515, '1': 0.485}

Caso 3: H(H|0>) deberia devolver |0>
  Estado resultante: [1.000+0.000j, 0.000+0.000j]
  Probabilidades: P(0)=1.000000, P(1)=0.000000
```

**Limitaciones.** Solo simula un único qubit, no hay entrelazamiento ni
varios qubits interactuando (eso necesitaría vectores de tamaño 2ⁿ y
matrices más grandes). Además, al ser una simulación clásica con números
de punto flotante, para muchos qubits esto se vuelve exponencialmente
caro, que es justo una de las razones por las que interesa construir
computadores cuánticos reales.

---

## Uso de herramientas de asistencia

Usé ChatGPT y Claude para resolver dudas puntuales de sintaxis en Python
(por ejemplo, cómo funciona `heapq` o la sintaxis de `random.randrange`),
y para revisar la redacción de este documento. La lógica matemática, la
implementación de los algoritmos y las pruebas están hechas por mí.
