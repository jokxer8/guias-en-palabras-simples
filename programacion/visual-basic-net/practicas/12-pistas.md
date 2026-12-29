# 12 · Pistas graduales

[← Capítulo](../capitulos/12-acceso-seguro-a-datos.md) · [Rectifica tu solución](12-rectifica-tu-solucion.md)

Intenta primero sin ayuda y registra cada pista abierta.

## Fácil

<details>
<summary>Pista 1</summary>

Saldo y número de filas no son lo mismo.

</details>

<details>
<summary>Pista 2</summary>

Qué búsqueda devuelve dos filas?

</details>

<details>
<summary>Pista 3</summary>

Read se invoca repetidamente hasta False.

</details>

<details>
<summary>Pista 4</summary>

While lector.Read() ... End While

</details>

## Intermedia

<details>
<summary>Pista 1</summary>

La consulta y el valor tienen vidas separadas.

</details>

<details>
<summary>Pista 2</summary>

Qué pasa si se reemplaza el parámetro por Caja?

</details>

<details>
<summary>Pista 3</summary>

Ordena el saldo y cuenta cada fila, incluida la de cero.

</details>

<details>
<summary>Pista 4</summary>

consulta.Parameters.AddWithValue("$nombre", ...)

</details>

## Difícil

<details>
<summary>Pista 1</summary>

Cero puede ser el dato de una fila.

</details>

<details>
<summary>Pista 2</summary>

Qué caso diferencia saldo cero de inexistencia?

</details>

<details>
<summary>Pista 3</summary>

Compara el contador antes/después de leer; verifica dos saldos.

</details>

<details>
<summary>Pista 4</summary>

Si cantidad = ... entonces informa ausencia, no según GetInt32.

</details>

