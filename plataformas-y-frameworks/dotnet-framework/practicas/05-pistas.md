# 05 · Pistas progresivas

[Capítulo](../capitulos/05-entiende-memoria-gc-y-jit.md) · [Rectificación](05-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Alias

<details>
<summary>Pista 1</summary>

Dos variables apuntan al mismo objeto.

</details>

<details>
<summary>Pista 2</summary>

Si agregas un valor por una referencia, qué ve la otra?

</details>

<details>
<summary>Pista 3</summary>

Dibuja dos flechas a una lista y una segunda casilla vacía.

</details>

<details>
<summary>Pista 4</summary>

Asigna alias=lista, añade por alias y comprueba Count en ambas.

</details>

## Intermedia · Null

<details>
<summary>Pista 1</summary>

Quitar una referencia no borra las demás.

</details>

<details>
<summary>Pista 2</summary>

Tras null en primera, aún existe referencia segunda?

</details>

<details>
<summary>Pista 3</summary>

Representa lista Rojo y alias; agrega Azul desde alias.

</details>

<details>
<summary>Pista 4</summary>

Asigna primera=null, modifica segunda, revisa Count sin dereferenciar null.

</details>

## Difícil · Dos listas

<details>
<summary>Pista 1</summary>

Alias y lista independiente no son la misma cosa.

</details>

<details>
<summary>Pista 2</summary>

Define A=[1], B=[9]; añade 3 por alias de A.

</details>

<details>
<summary>Pista 3</summary>

Dibuja A y alias→objeto uno, B→objeto dos, elimina flecha A después.

</details>

<details>
<summary>Pista 4</summary>

Añade vía alias, asigna A=null, compara Count(alias) y Count(B).

</details>
