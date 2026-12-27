# Pistas · 02 · Elige tipos para precios, texto y datos ausentes

[Regresa al enunciado](../capitulos/02-elige-tipos-para-precios-texto-y-datos-ausentes.md) · [Rectifica después del intento](02-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

NULL es ausencia

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué distingue agua gratuita y café sin precio?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra ausentes y conserva los cinco códigos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE precio IS ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

DECIMAL exacto, DATETIME(3) milisegundos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fechas conserva té limón?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Presenta solo confirmados con precio/nombre/fecha

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE precio IS ___ NULL`: decide la condición que excluye ausencia sin excluir 0 y conserva los demás campos.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Cero no es NULL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Té limón y Jugo pertenecen al mismo grupo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara IS NULL y =0 sin reemplazar

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ... WHERE precio ___ 0

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Distingue el precio desconocido del cero. En el SELECT pide solo la columna nombre.

</details>
