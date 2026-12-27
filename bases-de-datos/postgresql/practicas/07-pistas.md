# Pistas · 07 · Organiza consultas con CTE y ventanas

[Regresa al enunciado](../capitulos/07-organiza-consultas-con-cte-y-ventanas.md) · [Rectifica después del intento](07-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

PARTITION BY reinicia ventana

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué venta de norte tiene monto mayor?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Numera por zona y desempata IDs2 y4

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`ROW_NUMBER() OVER(PARTITION BY ___ ORDER BY monto ___,id)`: decide grupo y dirección principal antes de comparar el empate.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

CTE permite filtrar posiciones

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ID queda primero en norte si empatan?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Prepara ranking y filtra posición1

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WITH ranking AS (...) SELECT ... WHERE posicion=___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

ASC invierte elección

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál menor venta de sur?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara principio de cada ranking ascendente y descendente

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ORDER BY monto ___,id

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Muestra únicamente la venta de mayor monto por zona.

**Pista:** Pon el SELECT que incluye ROW_NUMBER en una segunda CTE y filtra afuera.

</details>
