# Pistas · 02 · Trabaja con tipos, conversiones y texto Unicode

[Regresa al enunciado](../capitulos/02-tipos-conversiones-y-texto-unicode.md) · [Rectifica después del intento](02-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

N marca texto Unicode

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué precio tiene Piñón?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Preserva ñ y decimal cero

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT N'___', CAST(___ AS decimal(8,2))`: completa texto Unicode e importe sin cambiar el tipo.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

TRY_CONVERT tolera valor inválido

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ocurre con 'por revisar'?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Muestra texto y conversión para tres entradas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): TRY_CONVERT(decimal(8,2), ___)

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

NULL no es cero

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cifra confirma un precio registrado?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara marca de error y resultado numérico cero

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Compara `TRY_CONVERT(...) IS ___` con `TRY_CONVERT(...)=___`: decide cuál detecta conversión inválida y cuál costo cero.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Puedes crear dos filas con `VALUES` y ponerle un alias a la columna.
2. Usa `TRY_CONVERT` con el tipo de destino `decimal(8,2)`.
3. Deja el texto de origen en la primera columna. ¿Qué te dice si la segunda queda en `NULL`?

</details>
