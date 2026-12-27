# Pistas · 11 · Consulta vistas e inspecciona planes

[Regresa al enunciado](../capitulos/11-consulta-vistas-e-inspecciona-planes.md) · [Rectifica después del intento](11-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Vista es consulta guardada

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué sala buscas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Selecciona por sala desde agenda

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT id FROM agenda WHERE sala=___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Mismo filtro debe conservar IDs

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filas son Sur en tabla y vista?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Emplea mismo orden ID en ambas y compara

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT id FROM ___ WHERE sala='Sur' ORDER BY id

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

EXPLAIN informa plan

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

SCAN o SEARCH prueba tiempo menor?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara plan antes/después para una misma sala y mismos datos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): EXPLAIN QUERY PLAN SELECT ... WHERE sala=...

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Anota primero lo que esperas observar.
2. Modifica el filtro, no la definición de la vista.

</details>
