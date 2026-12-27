# Pistas · 06 · Modela colecciones e inspecciona metadatos

[Regresa al enunciado](../capitulos/06-modela-colecciones-e-inspecciona-metadatos.md) · [Rectifica después del intento](06-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Referencia es un valor almacenado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ID corresponde autor ficticio?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Representa libro y autor como documentos separados

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): {_id:'L1',sala:'Norte',autor_id:___}

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Filtrar sala consulta libros

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué libro está en Sur?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Busca sala en colección libros y confirma referencia A1

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`db.libros.find({sala: ___})`; completa la sala y contrasta la referencia al documento de autor sin duplicar datos.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Metadato no garantiza referencia

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué autor falta para L3?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee documento del libro y busca su autor por ID en colección autores

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`db.autores.find({_id: ___})` y una lectura de metadatos; anota cuál consulta responde si existe realmente el autor.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo 06](../capitulos/06-modela-colecciones-e-inspecciona-metadatos.md) · [Capítulos](../capitulos/README.md)

Usa el mismo autor_id, una ubicación interna y un identificador distinto. Filtra por el camino ubicación.sala (sin tilde en el nombre del campo). La operación de metadatos pide el nombre de la colección, no los campos de sus fichas.

**Resultados esperados; ejecución pendiente.**

</details>
