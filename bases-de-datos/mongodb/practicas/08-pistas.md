# Pistas · 08 · Índices y planes de consulta

[Regresa al enunciado](../capitulos/08-indices-y-planes-de-consulta.md) · [Rectifica después del intento](08-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

explain informa plan observado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué IDs tienen categoría papel?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra papel y registra métricas antes de índice

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): db.fichas.find({categoria:'papel'}).explain('executionStats')

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

createIndex prepara acceso

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué debe mantenerse idéntico antes/después?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara los IDs reales, no solo el plan

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): db.fichas.createIndex({categoria:1})

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Plan depende de datos y filtros

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál campo no indexado usas en prueba?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Registra examined y returned por filtro en colección nueva

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): find({sala:'Norte'}).explain('executionStats')

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Volver al capítulo](../capitulos/08-indices-y-planes-de-consulta.md)

1. Usa una colección nueva y los mismos registros para ambas consultas.
2. Compara nReturned, documentos y claves examinados.
3. Confirma el índice con getIndexes.

</details>
