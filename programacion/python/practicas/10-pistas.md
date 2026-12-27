# Pistas progresivas · Capítulo 10

[← Capítulo](../capitulos/10-lee-una-tabla-csv.md)

Abre una pista a la vez y vuelve a intentarlo antes de pasar a la siguiente. Registra la ayuda utilizada.

## Fácil · Revisa préstamos

<details>
<summary>Pista 1</summary>

CSV distingue campos de comas internas.

</details>

<details>
<summary>Pista 2</summary>

¿Qué ocurre si falta un campo?

</details>

<details>
<summary>Pista 3</summary>

Cuenta cada fila en un solo grupo.

</details>

<details>
<summary>Pista 4</summary>

Primero `len(fila) == 2`, luego comprueba los textos.

</details>

## Intermedia · Suma cantidades

<details>
<summary>Pista 1</summary>

La estructura y el valor son reglas distintas.

</details>

<details>
<summary>Pista 2</summary>

¿Qué comprueba antes de convertir?

</details>

<details>
<summary>Pista 3</summary>

Primero comprueba forma; luego intenta convertir y aplica límite.

</details>

<details>
<summary>Pista 4</summary>

Solo suma dentro del caso aceptado; cuenta `ValueError` por separado.

</details>

## Difícil · Conserva un registro de revisión

<details>
<summary>Pista 1</summary>

Un resultado puede tener varios contadores.

</details>

<details>
<summary>Pista 2</summary>

¿Qué pasa si una fila viola más de una regla?

</details>

<details>
<summary>Pista 3</summary>

Revisa estructura antes de cantidad y elige un único grupo.

</details>

<details>
<summary>Pista 4</summary>

Usa `try` para la conversión y otro `try` alrededor de la llamada para la ausencia.

</details>

[Rectifica tu solución](10-rectifica-tu-solucion.md)
