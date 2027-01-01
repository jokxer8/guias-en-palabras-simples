# Pistas · 17 · Práctica fácil: catálogo y consultas

[Regresa al enunciado](../capitulos/17-practica-facil-catalogo-y-consultas.md) · [Rectifica después del intento](17-rectifica-tu-solucion.md)

Abre una pista a la vez y registra cuál necesitaste.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

>= admite igualdad.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué ocurre con ID 5 y 3?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Ordena primero por cantidad; el desempate usa el ID.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

WHERE cantidad ___ 5 ORDER BY cantidad ___, id ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

COUNT(cantidad) no cuenta NULL.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Cuántos registros de Este tienen número?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Incluye el cero en valores confirmados y conserva repetidos legítimos.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

SELECT zona, COUNT(___), COUNT(___), SUM(___) FROM fichas GROUP BY ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

Una unión externa conserva la fila izquierda aunque no encuentre pareja.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué ID tiene pedido con valor 0 y qué ID carece de coincidencia?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Cuenta columna del pedido, no COUNT(*) del resultado de la unión.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

FROM catalogo c LEFT JOIN pedidos p ON c.id = ___ GROUP BY c.id

</details>
