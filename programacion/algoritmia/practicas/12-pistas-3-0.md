# Pistas · Capítulo 12

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

Contar exige visitar cada ficha, aunque ya haya una coincidencia.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué sucede cuando hallas el segundo 3?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Traza acumulador 0→1→1→2→2.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

si valor = 3: contador ← contador + ...

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Copia y original se mantienen por separado.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Cuántas apariciones de 9 debe conservar la copia?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Ordena [9,4,9,6] en copia y luego recorre para cada consulta.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

copia [4,6,9,9]; contar(9), contar(5), contar(6)...

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

Una copia representa un instante, no cambios futuros.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Si original cambia de [A,C] a [A,B,C], qué responde la vieja copia a B?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Escribe estado de origen previo, estado nuevo, copia, y consulta pendiente.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

antes de consultar: si versión de copia ≠ versión origen: ...

</details>
