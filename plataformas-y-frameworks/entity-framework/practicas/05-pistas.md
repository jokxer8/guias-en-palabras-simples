# 05 · Pistas progresivas

[Capítulo](../capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Rectificación](05-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Estantes

<details>
<summary>Pista 1</summary>

Padre puede tener cero hijos.

</details>

<details>
<summary>Pista 2</summary>

Qué FK reciben los dos libros del segundo estante?

</details>

<details>
<summary>Pista 3</summary>

Tabla Estante Id 1,2 y Libro Id 1,2 ambas FK 2.

</details>

<details>
<summary>Pista 4</summary>

Une libros al Id del padre, conserva estante vacío.

</details>

## Intermedia · Ficha opcional

<details>
<summary>Pista 1</summary>

Uno-a-cero/uno no exige ficha en ambos.

</details>

<details>
<summary>Pista 2</summary>

A 3 libros y ficha, B 1 libro sin ficha: recuento total?

</details>

<details>
<summary>Pista 3</summary>

Dibuja FK de cada hijo y clave compartida Ficha para A.

</details>

<details>
<summary>Pista 4</summary>

Crea entidades A/B, vincula hijos y ficha solo A; guarda y consulta.

</details>

## Difícil · Huérfano

<details>
<summary>Pista 1</summary>

Padre inexistente no admite un hijo referenciado.

</details>

<details>
<summary>Pista 2</summary>

Si dos estantes 1,2 y FK 99, qué falta?

</details>

<details>
<summary>Pista 3</summary>

Cuenta dos libros en A, uno en B; respeta ficha solo A.

</details>

<details>
<summary>Pista 4</summary>

Comprueba clave referenciada antes de agregar; consulta cada estante y recuento de claves de libros.

</details>
