# 06 · Pistas progresivas

[Capítulo](../capitulos/06-hojas-libros-y-referencias-explicitas.md) · [Rectificación](06-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Hoja explícita

<details>
<summary>Pista 1</summary>

ThisWorkbook identifica libro que contiene el código.

</details>

<details>
<summary>Pista 2</summary>

A1 de qué hoja debe consultarse?

</details>

<details>
<summary>Pista 3</summary>

Escribe en tu ficha libro→Datos→A1.

</details>

<details>
<summary>Pista 4</summary>

Usa ThisWorkbook.Worksheets("Datos").Range("A1").Value y muestra.

</details>

## Intermedia · Hoja activa

<details>
<summary>Pista 1</summary>

ActiveSheet puede cambiar al hacer clic; hoja nombrada no.

</details>

<details>
<summary>Pista 2</summary>

Si Datos=7 y Otra=20, cuál requiere el enunciado?

</details>

<details>
<summary>Pista 3</summary>

Activa Otra y conserva el valor de Datos en una ficha.

</details>

<details>
<summary>Pista 4</summary>

No uses Range sin calificar; fija Worksheets("Datos").

</details>

## Difícil · Copia activa

<details>
<summary>Pista 1</summary>

ThisWorkbook y ActiveWorkbook pueden ser diferentes.

</details>

<details>
<summary>Pista 2</summary>

Dónde vive el código y de cuál debe salir el valor?

</details>

<details>
<summary>Pista 3</summary>

Registra copia A: Datos=15, B: Datos=99, luego activa B.

</details>

<details>
<summary>Pista 4</summary>

Invoca desde editor el procedimiento de A; conserva la referencia completa.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Volver al capítulo](../capitulos/06-hojas-libros-y-referencias-explicitas.md) · [Solución](06-rectifica-tu-solucion.md)

1. Crea referencias libro, ventas y devoluciones con Set.
2. Lee A2 de cada una; CLng convierte el número entero de Excel a Long.
3. Resta las devoluciones a las ventas y usa CStr antes de unirlo al texto.

</details>
