# 05 · Pistas progresivas

[Capítulo](../capitulos/05-filtra-objetos-y-exporta-csv.md) · [Rectificación](05-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Tope

<details>
<summary>Pista 1</summary>

-le incluye valor exacto.

</details>

<details>
<summary>Pista 2</summary>

Cuáles de X2,Y6,Z4 no superan 4?

</details>

<details>
<summary>Pista 3</summary>

Marca cada ficha y conserva nombre solamente.

</details>

<details>
<summary>Pista 4</summary>

Where-Object con Cantidad -le 4 y luego Select-Object Nombre.

</details>

## Intermedia · Exportación

<details>
<summary>Pista 1</summary>

La salida CSV debe estar fuera de carpeta de origen.

</details>

<details>
<summary>Pista 2</summary>

A1,B5,C6: qué filas superan criterio?

</details>

<details>
<summary>Pista 3</summary>

Conserva tabla de nombres y cantidad, destino nuevo y recuento.

</details>

<details>
<summary>Pista 4</summary>

Filtra, exporta con encabezados, reimporta y mide Count.

</details>

## Difícil · Comparación

<details>
<summary>Pista 1</summary>

Import-Csv devuelve cantidades como texto.

</details>

<details>
<summary>Pista 2</summary>

Tope 5 incluye 0,5 y tope 10 incluye todos?

</details>

<details>
<summary>Pista 3</summary>

Dibuja dos tablas: A0,B5,C6,D10 y diferencia esperada.

</details>

<details>
<summary>Pista 4</summary>

Exporta a dos destinos nuevos; al reimportar convierte cantidad mediante [int] antes de comparar.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al capítulo](../capitulos/05-filtra-objetos-y-exporta-csv.md)

Cambia `-lt` por `-le`. Después de importar, puedes usar `$releidos.Nombre`; el archivo temporal de cada ejecución es distinto.

</details>
