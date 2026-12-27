# 13 · Pistas progresivas

[Capítulo](../capitulos/13-practica-intermedia-identifica-duplicados.md) · [Rectificación](13-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Contenido

<details>
<summary>Pista 1</summary>

Igualdad de bytes suele dar misma huella.

</details>

<details>
<summary>Pista 2</summary>

Define a=ABC,b=ABC,c=ABD; nombres distintos.

</details>

<details>
<summary>Pista 3</summary>

Anota tres huellas y qué par coincide, no sus valores supuestos.

</details>

<details>
<summary>Pista 4</summary>

Get-FileHash con algoritmo SHA256; compara propiedad Hash.

</details>

## Intermedia · Grupo

<details>
<summary>Pista 1</summary>

Count de grupo mayor que uno detecta candidatos.

</details>

<details>
<summary>Pista 2</summary>

Define tres ABC y dos distintos DEF y GHI.

</details>

<details>
<summary>Pista 3</summary>

Tabla huella, número de miembros y nombres.

</details>

<details>
<summary>Pista 4</summary>

Agrupa por Hash; filtra grupos Count>1.

</details>

## Difícil · Cambio

<details>
<summary>Pista 1</summary>

Un solo byte altera huella; el tamaño puede no variar.

</details>

<details>
<summary>Pista 2</summary>

En tres ABC y dos distintos, cambia una copia a ABX.

</details>

<details>
<summary>Pista 3</summary>

Antes grupo 3; después espera 2 y sin eliminación.

</details>

<details>
<summary>Pista 4</summary>

Recalcula hash, agrupa de nuevo y contrasta nombres y recuento.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Capítulo](../capitulos/13-practica-intermedia-identifica-duplicados.md)

Copia físicamente el archivo en vez de escribir el texto de nuevo, pues la codificación o el salto de línea pueden cambiar la huella. El filtro cuenta elementos del grupo, no letras. Comprueba errores y cuenta los archivos sin hacer cambios adicionales.

[Rectifica tu solución](13-rectifica-tu-solucion.md)

</details>
