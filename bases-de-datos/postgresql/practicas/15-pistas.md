# Pistas · 15 · Práctica avanzada: recuperar el catálogo y verificarlo

[Regresa al enunciado](../capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md) · [Rectifica después del intento](15-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Respaldo es archivo de una base

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué estaciones incluye origen?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Antes de copiar guarda filas y conteos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): pg_dump -Fc -f archivo-nuevo origen

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Destino no debe tener tablas anteriores

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué total y cantidad de estaciones esperas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Coteja tres filas y suma tras restaurar

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): pg_restore --exit-on-error -d destino archivo-nuevo

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Recuperación no certifica permisos por sí sola

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa si faltan estación0 o ACL?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara filas completas, versión y permisos pendientes

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ... ORDER BY id; lista de objetos y permisos

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md)

Usa nombres nuevos y un archivo distinto. El filtro > 1 excluye las estaciones de 0 y 1. Éxito del comando, comparación por identificador y comprobación de permisos son evidencias distintas.

Anota las decisiones y la predicción antes de consultar la [solución](15-rectifica-tu-solucion.md).

</details>
