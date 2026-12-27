# Pistas · 14 · Práctica intermedia: demanda por horario y mantenimiento

[Regresa al enunciado](../capitulos/14-practica-intermedia-demanda-por-horario-y-mantenimiento.md) · [Rectifica después del intento](14-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Agrupa por hora

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Dónde cae solicitud08:59?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa y ordena a partir de hora truncada

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`GROUP BY date_trunc(___,momento)`: elige la unidad temporal y construye el total de demanda.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Intervalo semiabierto excluye extremo final

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

A qué tramo pertenece 10:00?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Usa >=09:00 y <10:00 para evitar duplicado

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE momento >= ... AND momento < ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Ventanas consecutivas no solapan

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál registro queda fuera de 09–11?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Suma ambos tramos, compara total y fila restante

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Define dos ventanas contiguas con `momento >= ___ AND momento < ___`; calcula su demanda por separado y comprueba qué queda fuera del global.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/14-practica-intermedia-demanda-por-horario-y-mantenimiento.md)

Agrupa usando date_trunc y suma cantidad. Para una hora completa usa dos límites: >= inicio y < fin, no BETWEEN. La demanda observada no demuestra que una estación esté disponible.

Anota las decisiones y la predicción antes de consultar la [solución](14-rectifica-tu-solucion.md).

</details>
