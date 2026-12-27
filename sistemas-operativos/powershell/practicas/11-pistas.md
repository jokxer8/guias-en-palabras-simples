# 11 · Pistas progresivas

[Capítulo](../capitulos/11-comprueba-version-y-comandos-disponibles.md) · [Rectificación](11-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Existencia

<details>
<summary>Pista 1</summary>

Get-Command busca metadatos.

</details>

<details>
<summary>Pista 2</summary>

Get-Date normalmente existe; nombre imposible no.

</details>

<details>
<summary>Pista 3</summary>

Distingue nombre devuelto de error de búsqueda.

</details>

<details>
<summary>Pista 4</summary>

Consulta ambos nombres mediante Get-Command, manejo seguro de error.

</details>

## Intermedia · Fuente

<details>
<summary>Pista 1</summary>

PSVersionTable identifica edición y versión; Source identifica procedencia si disponible.

</details>

<details>
<summary>Pista 2</summary>

Cuál dato confirma que Get-ChildItem se reconoció?

</details>

<details>
<summary>Pista 3</summary>

Haz tabla nombre, versión, presencia y fuente.

</details>

<details>
<summary>Pista 4</summary>

Get-Command -Name y selección de Name,CommandType,Source; registra resultado.

</details>

## Difícil · Compatibilidad

<details>
<summary>Pista 1</summary>

Un comando presente podría comportarse distinto en otra versión.

</details>

<details>
<summary>Pista 2</summary>

Qué falta además de presencia para afirmar compatibilidad?

</details>

<details>
<summary>Pista 3</summary>

Tres filas: Get-Date,Get-Command,nombre inventado.

</details>

<details>
<summary>Pista 4</summary>

Captura metadatos y marca ejecución pendiente; incluye entorno exacto.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

Anota versión, nombre consultado y si apareció ficha. No instales paquetes para cambiar el resultado.

[Volver al capítulo](../capitulos/11-comprueba-version-y-comandos-disponibles.md)

</details>
