# Pistas · 04 · Actualiza documentos con operadores

[Regresa al enunciado](../capitulos/04-actualiza-documentos-con-operadores.md) · [Rectifica después del intento](04-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

$inc usa delta

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué queda de dos copias menos una?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra ID4 y verifica cantidad

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): updateOne({_id:4},{$inc:{copias:___}})

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

$set asigna el valor

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Segunda asignación idéntica modifica algo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Registra matchedCount y modifiedCount después de cada llamada

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`updateOne({_id: ___},{$set:{estado: ___}})`: escoge el ID y nuevo texto; recupera luego la ficha para contrastar los demás campos.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Filtro exacto protege otros documentos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa con ID99?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Comprueba cantidades de 6 y7 antes/después de dos operaciones

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`updateOne({_id: ___},{$inc:{cantidad: ___}})`. Repite con el ID inexistente y compara los dos documentos iniciales; no uses filtro vacío.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Filtra con el identificador 402.
2. Usa $set, no $inc, para cambiar revisado.
3. La segunda asignación idéntica coincide, pero no modifica.

[Rectifica tu solución](04-rectifica-tu-solucion.md)

</details>
