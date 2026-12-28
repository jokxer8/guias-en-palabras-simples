# Pistas · 09 · Operaciones por lotes

[Regresa al enunciado](../capitulos/09-operaciones-por-lotes.md) · [Rectifica después del intento](09-rectifica-tu-solucion.md)

Abre una pista a la vez. Los huecos ___ no son código listo para ejecutar.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Dos fichas con el mismo _id no pueden coexistir.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿En qué posición está la orden que repite 10?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Haz una tabla inicial y añade una fila por orden exitosa; deja sin intentar lo que corresponda.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Escribe `bulkWrite([orden1,orden2,orden3],{ordered:___})`; decide qué filas permanecen al llegar al error.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

En modo libre no hay orden garantizado; usa órdenes independientes.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué orden no puede insertar su identificador?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Separa en tu tabla tres columnas: ID, sala inicial y sala final por modo.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Para actualizar usa `{updateOne:{filter:{_id:___},update:{$set:{sala:___}}}}`; todavía debes elegir los valores y el modo.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

Detener órdenes no equivale a retroceder las ya exitosas.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué escritura precede al duplicado y qué escritura lo sigue?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Compara la fila 31 de la corrida con error y la corrida de control, usando una colección nueva.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Dibuja 30/original → orden 31 → error en ___ → estado ___; no completes con una regla de transacción.

</details>

