# Pistas · 10 · Ordena y detecta duplicados

[Regresa al enunciado](../capitulos/10-ordena-y-detecta-duplicados.md) · [Rectifica después del intento](10-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

ROW_NUMBER enumera cada grupo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál id es mayor por código?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa ventana por código y ordena DESC

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY id ___)

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

ASC cambia prioridad

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ID conserva cada grupo si eliges menor?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Conserva n=1 tras ordenar ASC

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WITH ranking AS (...) SELECT ... WHERE n=1

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Numerar conserva fila

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué n se excluirían de última por cada código?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara n>1 sin ejecutar DELETE y total seis

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT ..., ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY id ___) AS n FROM ...`: decide dirección para conservar último. Muestra todas las filas, después usa n para identificar excluidas.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Anota primero lo que esperas observar.
2. Invierte el orden con que se numera cada grupo, no el orden final.

</details>
