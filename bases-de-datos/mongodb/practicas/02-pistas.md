# Pistas · 02 · Inserta y consulta documentos

[Regresa al enunciado](../capitulos/02-inserta-y-consulta-documentos.md) · [Rectifica después del intento](02-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

_id debe ser único

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué valor booleano corresponde disponible?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Inserta fichas 1 y2 y consulta todos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): db.fichas.insertMany([{ _id:1, disponible: ___ }, ...])

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Booleano distinto de texto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué salas tienen abierta true?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta tres fichas y el grupo true por separado

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): db.salas.find({ abierta: ___ })

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Duplicado de ID se rechaza

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filtro encuentra true booleano pero no cadena?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara filtros, intenta ID repetido y revisa fuente

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Compara `find({disponible: ___})` para ambos tipos, sin comillas alrededor del booleano; intenta el ID duplicado y registra recuentos antes y después. Decide qué valor admite cada consulta.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. La colección debe estar ausente antes de escribir.
2. Elige dos identificadores verdaderos y un valor falso.
3. Primero consulta todos; luego filtra el campo prestado.

</details>
