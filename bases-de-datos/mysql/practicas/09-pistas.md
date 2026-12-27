# Pistas · 09 · Reutiliza consultas y lee JSON

[Regresa al enunciado](../capitulos/09-reutiliza-consultas-y-lee-json.md) · [Rectifica después del intento](09-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Procedimiento recibe ID

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué banco tiene 3?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Invoca procedimiento existente solo para 3

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): CALL ver_banco_09(___)

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

PREPARE conserva texto SQL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cambia entre IDs 2 y3?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Reutiliza nombre de sentencia, cambia parámetro

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SET @ficha = ___; EXECUTE ... USING @ficha

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

COALESCE sustituye valor de fila existente

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa con ID9?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara conteos de resultado 2 y9

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): DEALLOCATE PREPARE ___

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Vuelve a preparar la consulta del ejemplo porque ya la liberaste. Cambia `@ficha` antes de cada `EXECUTE`, no el texto del `SELECT`.

 ·

</details>
