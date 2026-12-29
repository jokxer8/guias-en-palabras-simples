# Pistas · 11 · Cursores y procesamiento por lotes

[Regresa al enunciado](../capitulos/11-cursores-y-procesamiento-por-lotes.md) · [Rectifica después del intento](11-rectifica-tu-solucion.md)

Abre una pista a la vez.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Filtro por unidades, no ID.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Cuál registro tiene cero?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Ordena los IDs solo después de filtrar.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

WHERE unidades ___ 1 ORDER BY ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

COUNT cuenta elementos, no suma IDs.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué queda por encima de 15?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Traza colección en ambos casos y comprueba COUNT antes de acceder.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

SELECT id BULK COLLECT INTO ___ ... WHERE id ___ 4

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

FORALL aplica DML por elementos seleccionados.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Cuál fila no se debe cambiar?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Empareja ID y valor de cada posición, compara también fila intacta.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Plan: ids=(10,12); valores=(___,___); UPDATE con WHERE id=___; transacción: ___

</details>
