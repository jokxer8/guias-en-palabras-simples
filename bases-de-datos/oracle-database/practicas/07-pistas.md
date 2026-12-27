# Pistas · 07 · Operaciones de filas y transacciones

[Regresa al enunciado](../capitulos/07-operaciones-de-filas-y-transacciones.md) · [Rectifica después del intento](07-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

ROLLBACK vuelve último commit

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué valor cambia solo en fila1?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Confirma dos filas, actualiza y revierte

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): UPDATE ... SET cantidad=... WHERE id=1; ROLLBACK

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

SAVEPOINT marca estado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cambio ocurrió antes de crear marca?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Anota estados tras cambio, marca y eliminación

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SAVEPOINT marca; DELETE ... WHERE id=2; ROLLBACK TO marca

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Reversión parcial distingue cambios

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué permanece tras volver a marca?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara filas tras rollback a marca y total, sin DDL

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ROLLBACK TO marca; SELECT ...; ROLLBACK

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Volver al capítulo](../capitulos/07-operaciones-de-filas-y-transacciones.md)

1. Crea la tabla solo en un esquema desechable y en sesión nueva con autocommit desactivado.
2. Confirma las filas originales antes de modificar.
3. Deshacer hasta la marca no es lo mismo que deshacer toda la transacción.

</details>
