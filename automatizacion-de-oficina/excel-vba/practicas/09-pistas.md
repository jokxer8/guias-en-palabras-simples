# 09 · Pistas graduales

[← Capítulo](../capitulos/09-formato-condicional-y-rangos-combinados.md) · [Rectifica tu solución](09-rectifica-tu-solucion.md)

Intenta primero sin ayuda; registra cada pista que abras.

## Fácil

<details>
<summary>Pista 1</summary>

El color depende de una comparación.

</details>

<details>
<summary>Pista 2</summary>

Qué números son iguales al umbral?

</details>

<details>
<summary>Pista 3</summary>

La condición se aplica a A2:A6; usa constante inclusiva.

</details>

<details>
<summary>Pista 4</summary>

FormatConditions.Add(xlCellValue, ..., 5)

</details>


## Intermedia

<details>
<summary>Pista 1</summary>

Merge conserva el valor superior izquierdo.

</details>

<details>
<summary>Pista 2</summary>

Cuál de las celdas B1:C1 está ocupada?

</details>

<details>
<summary>Pista 3</summary>

Antes de combinar verifica ambas celdas sin modificar nada.

</details>

<details>
<summary>Pista 4</summary>

If Application.WorksheetFunction.CountA(...) = 0 Then

</details>


## Difícil

<details>
<summary>Pista 1</summary>

Las dos decisiones no dependen entre sí.

</details>

<details>
<summary>Pista 2</summary>

Cuántas filas iguales a 6 existen?

</details>

<details>
<summary>Pista 3</summary>

La comparación sin igualdad omite ambos 6; verifica el criterio y CountA.

</details>

<details>
<summary>Pista 4</summary>

Set regla = valores.FormatConditions.Add(xlCellValue, ..., ...)

</details>

