# Pistas · 09 · Edita y revierte en una transacción

[Regresa al enunciado](../capitulos/09-edita-y-revierte-en-una-transaccion.md) · [Rectifica después del intento](09-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

ROLLBACK restaura cambios pendientes

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fila corresponde id2?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee antes, cambia solo esa fila y consulta antes de revertir

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): BEGIN; UPDATE prestamos SET estado=___ WHERE id=2

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

DELETE restringido por WHERE

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál ID deja de verse temporalmente?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara lista antes/durante/después

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): DELETE FROM prestamos WHERE id=___; ROLLBACK

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Éxito no significa afectación

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántas filas tiene id99?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara SELECT previo para ID99 y válido

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ... WHERE id=99; después prueba id=1

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

No uses `DELETE`. Mueve la condición al ID 2 y conserva la última lectura, fuera de la transacción.

 ·

</details>
