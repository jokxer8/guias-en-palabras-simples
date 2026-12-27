# Pistas · Capítulo 04

[Volver al capítulo](../capitulos/04-encuentra-el-mayor-valor-de-una-lista.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

El máximo representa un valor leído, no un número elegido.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Después de leer -9, qué se compara con -2?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Registra máximo después de cada lectura -9,-2,-7.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

máximo ← …; si actual … máximo: actualizar …; comprueba cuál inicio funciona con todos los valores negativos.

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

No puedes acceder al primer elemento si no existe.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Cuál es el máximo si los dos primeros valores son 5?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Separa primero lista vacía, luego lista de uno y lista con empate.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

si lista vacía: informar ausencia; si no: máximo ← ...

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

Si todos son negativos, cero es mayor, pero no pertenece a la lista.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué significa que el resultado no aparezca en la entrada?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Compara comenzar con 0 frente a comenzar con el primer elemento en [-4,-6].

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

si hay elementos: máximo ← lista[primera posición]; recorrer restantes...

</details>
