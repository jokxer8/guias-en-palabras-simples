# Pistas · Capítulo 08

[Volver al capítulo](../capitulos/08-prueba-la-busqueda-binaria-con-datos-ordenados.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

El centro usa parte entera de la media de los límites.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Para índices 0 a 4, cuál es el centro?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Escribe izquierda, derecha, centro y valor leído.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

centro ← parte entera de (0+4)÷2; comparar lista[centro] con ...

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Descarta solo mitad que no puede contener el objetivo.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Si centro 9 es mayor que 8, qué lado conservar?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Traza (0,4), nuevo extremo y siguiente centro; para [] no hay intervalo válido.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

si objetivo < lista[c]: derecha ← c−1; si mayor: izquierda ← ...

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

La comparación central descarta por valor solo con orden garantizado.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

En [12,2,9,5], sabes que todo lo anterior a 9 es menor?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Compara buscar linealmente sin cambiar o ordenar una copia identificada.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

recorrer original por índice, si valor = objetivo devolver índice...

</details>
