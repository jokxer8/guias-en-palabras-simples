# 01 · Pistas progresivas

[Capítulo](../capitulos/01-reconoce-la-consola-y-sus-objetos.md) · [Rectificación](01-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Tamaños

<details>
<summary>Pista 1</summary>

Length mide bytes, no letras ni caracteres.

</details>

<details>
<summary>Pista 2</summary>

Cuántos bytes hay en vacio.txt y nota.txt del ejercicio?

</details>

<details>
<summary>Pista 3</summary>

Anota dos filas nombre y longitud esperada antes de usar la consola.

</details>

<details>
<summary>Pista 4</summary>

Une Get-ChildItem -LiteralPath . -File con Sort-Object Name y Select-Object Name,Length mediante tuberías.

</details>

## Intermedia · Proyección

<details>
<summary>Pista 1</summary>

Select-Object elige propiedades, no cambia el fichero.

</details>

<details>
<summary>Pista 2</summary>

Al agregar z.txt, cuál queda último al ordenar por Name?

</details>

<details>
<summary>Pista 3</summary>

Predice tres nombres y compara con tabla que incluye Length.

</details>

<details>
<summary>Pista 4</summary>

Cambia únicamente Select-Object Name,Length a Select-Object Name.

</details>

## Difícil · Inventario

<details>
<summary>Pista 1</summary>

PSVersionTable registra versión; longitud no acredita contenido.

</details>

<details>
<summary>Pista 2</summary>

Define a.txt con AB, b.txt con XYZ y c.txt vacío.

</details>

<details>
<summary>Pista 3</summary>

Conserva dos evidencias: versión y filas del inventario.

</details>

<details>
<summary>Pista 4</summary>

Consulta PSVersionTable y después lista propiedades; contrasta manualmente cada nombre.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al capítulo](../capitulos/01-reconoce-la-consola-y-sus-objetos.md)

1. Anota qué esperas que cambie y qué debe quedar igual.
2. Cambia una cosa a la vez. Length viene del objeto que recibió Select-Object.

</details>
