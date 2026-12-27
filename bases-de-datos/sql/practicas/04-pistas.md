# Pistas · 04 · Agrupa filas y filtra grupos

[Regresa al enunciado](../capitulos/04-agrupa-y-filtra-grupos.md) · [Rectifica después del intento](04-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT(*) cuenta filas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Sur incluye una revisión hecha sin minutos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra estado antes de agrupar y cuenta por sala

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE estado=___ GROUP BY sala`: elige el estado y una agregación que también cuente filas sin minutos.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT(minutos) ignora NULL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué condición decide cuáles salas quedan?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Calcula suma y conteo medido por grupo antes de excluir

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): HAVING COUNT(minutos) ___ 2

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT(*) y COUNT(columna) no iguales

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué indica la revisión Sur sin minutos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta filas y mediciones de Norte y Sur

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT sala,COUNT(___),COUNT(___) ... GROUP BY sala`: decide cuál cuenta todas las filas y cuál solo mediciones.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Conserva solo las salas con dos mediciones numéricas y no cambies el filtro de estado.

**Pista:** Compara COUNT(*) con COUNT(minutos).

</details>
