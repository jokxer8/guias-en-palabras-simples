# Pistas por reto · C# 12

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md) · [Rectificación](./12-rectifica-tu-solucion.md)

Abre una pista cada vez. Intenta el ejercicio de nuevo antes de abrir la siguiente.

## Fácil

<details><summary>Pista 1</summary>

Identificar por ID evita que títulos repetidos confundan.

</details>

<details><summary>Pista 2</summary>

Qué pasa con ID 11 cuando marcas 12?

</details>

<details><summary>Pista 3</summary>

Dibuja dos filas, conserva la primera y cambia solo el campo Lista del segundo.

</details>

<details><summary>Pista 4</summary>

Busca t.Id == 12; si no encuentras, no crees candidato.

</details>

## Intermedio

<details><summary>Pista 1</summary>

Una copia candidata debe contener la colección completa.

</details>

<details><summary>Pista 2</summary>

Qué estados de IDs 11 y 13 nunca deberían cambiar?

</details>

<details><summary>Pista 3</summary>

Recupera y valida los tres IDs; actualiza solo 12; repite con 999 en otra carpeta.

</details>

<details><summary>Pista 4</summary>

Escribe solo candidato nuevo después de encontrar el ID; abre de nuevo para comparar los tres estados.

</details>

## Difícil

<details><summary>Pista 1</summary>

JSON legible no equivale a registros válidos.

</details>

<details><summary>Pista 2</summary>

Qué caso falla sintaxis y cuál tiene una lista válida pero IDs repetidos?

</details>

<details><summary>Pista 3</summary>

Prueba [] y { por separado, luego duplicados; conserva cada fuente antes y después.

</details>

<details><summary>Pista 4</summary>

Deserializa lista, valida unicidad por ID antes de buscar/escribir; si falla termina con aviso.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md)

## S3 · Marca completa una tarea

Busca por ID, no por título. Separa la regla que modifica la lista de la que lee o escribe el archivo.

## S4 · Distingue un archivo vacío de una lista vacía

Captura por separado `JsonException` y los errores de acceso a archivos; valida IDs tras la deserialización.

</details>
