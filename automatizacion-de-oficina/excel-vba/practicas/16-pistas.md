# Pistas · capítulo 16

[← Capítulo y enunciados](../capitulos/16-practicas-intermedias.md) · [Rectificaciones](16-rectifica-tu-solucion.md)

Abre una pista a la vez tras intentar.

## Fácil


<details>
<summary>Pista 1</summary>

La posición final no es el recuento.

</details>

<details>
<summary>Pista 2</summary>

Cuántos huecos hay antes de T4?

</details>

<details>
<summary>Pista 3</summary>

Contrasta ultima-1 con recorrer las filas.

</details>

<details>
<summary>Pista 4</summary>

Usa contador = 0 y suma solo cuando Cells(fila,1).Value <> ""; comienza por fila 2.

</details>

## Intermedia


<details>
<summary>Pista 1</summary>

AutoFilter modifica visibilidad, no cantidad de filas de datos.

</details>

<details>
<summary>Pista 2</summary>

Cuál columna contiene Estado?

</details>

<details>
<summary>Pista 3</summary>

Compara códigos visibles con filas originales; evita contar encabezado.

</details>

<details>
<summary>Pista 4</summary>

Usa Registros.Range.AutoFilter Field:=2, Criteria1:="Abierto" y contrasta con otra condición.

</details>

## Difícil


<details>
<summary>Pista 1</summary>

CountIf cuenta todas las coincidencias; cero no es vacío de texto aquí.

</details>

<details>
<summary>Pista 2</summary>

Cuáles códigos aparecen en dos filas aunque cambie mayúscula?

</details>

<details>
<summary>Pista 3</summary>

Antes de CountIf decide si la celda está vacía.

</details>

<details>
<summary>Pista 4</summary>

Prueba WorksheetFunction.CountIf(hoja.Range("A2:A7"), hoja.Cells(fila,1).Value) > 1 dentro de la rama no vacía.

</details>
