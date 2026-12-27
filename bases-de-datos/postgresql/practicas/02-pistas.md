# Pistas · 02 · Elige tipos exactos y booleanos

[Regresa al enunciado](../capitulos/02-elige-tipos-exactos-y-booleanos.md) · [Rectifica después del intento](02-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

numeric conserva precisión decimal

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuánto resulta 2.00 + 0.20?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Suma misma cantidad a las tres tarifas conservando numeric

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT nombre, tarifa + ___ FROM estaciones

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

IS TRUE no incluye NULL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Centro está confirmado? Río tiene estado?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Haz dos consultas por confirmadas y ausentes

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE abierta IS ___; otra IS NULL

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

IS FALSE no igual a pendiente

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál evidencia falta de Río?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara tres grupos y distingue desconocido

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE abierta IS ___` para falso confirmado y `WHERE abierta IS ___` para desconocido; compara ambas salidas con las tres estaciones.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Devuelve únicamente la estación confirmada como cerrada. Conserva nombre y tarifa original en la salida.

Trabaja con la misma expresión WITH. Busca un predicado que acepte solo false, no NULL. No uses una comparación de texto.

</details>
