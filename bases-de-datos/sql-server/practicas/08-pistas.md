# Pistas · 08 · Recibe un lote en un procedimiento

[Regresa al enunciado](../capitulos/08-recibe-un-lote-en-un-procedimiento.md) · [Rectifica después del intento](08-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

TVP es parámetro de lote

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuánto Papel se recibió en A?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa tres entradas por material

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`GROUP BY ___` y `SUM(___)`: decide campos del lote A.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Cada variable pertenece a su llamada

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué material falta en B?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Declara variable nueva con Cartón4,Tinta2

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): EXEC procedimiento @lote=...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

No acumula llamadas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué suma tiene cada lote?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Suma cantidades de entrada y grupos separados

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT SUM(___) FROM @lote`: completa el importe a comparar; ejecuta cada lote independiente y comprueba que no se arrastran resultados.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Enunciado](../capitulos/08-recibe-un-lote-en-un-procedimiento.md)

Conserva el procedimiento. Declara una variable vacía del mismo tipo y pon las tres filas en un lote nuevo. Compara materiales e importes.

</details>
