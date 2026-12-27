# Pistas · 11 · Restaura una copia en una base aislada

[Regresa al enunciado](../capitulos/11-restaura-una-copia-en-una-base-aislada.md) · [Rectifica después del intento](11-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

pg_dump es copia de una base

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál destino está vacío?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Elige archivo nuevo e identifica origen

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): pg_dump -Fc -f archivo-nuevo origen

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

pg_restore --list inspecciona

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filas y definición deberían coincidir?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Restaura en base distinta, ordena id y coteja

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): pg_restore -d destino archivo-nuevo

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Copia no incluye cambios futuros

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa al añadir caja4 solo en origen?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara conteos 4/3 y limitaciones de otros objetos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT ___,___ FROM cajas ORDER BY ___`: elige campos y orden, compara las dos bases tras añadir la fila al origen; no declares copia íntegra de infraestructura.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/11-restaura-una-copia-en-una-base-aislada.md)

No uses el mismo destino ni sobreescribas el archivo anterior.

Anota tu predicción antes de consultar la [solución](11-rectifica-tu-solucion.md).

</details>
