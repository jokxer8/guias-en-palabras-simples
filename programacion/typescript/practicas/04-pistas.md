# 04 · Pistas graduales

[← Capítulo](../capitulos/04-condiciones-uniones-null-y-estrechamiento.md) · [Rectifica tu solución](04-rectifica-tu-solucion.md)

Abre una pista solo si te atascas en esa práctica; intenta primero por tu cuenta.

## Fácil

<details>
<summary>Pista 1</summary>

Null significa ausencia, no número cero

</details>

<details>
<summary>Pista 2</summary>

Cero es dato presente?

</details>

<details>
<summary>Pista 3</summary>

Compara explícitamente null

</details>

<details>
<summary>Pista 4</summary>

if (lectura === ...)

</details>

## Intermedia

<details>
<summary>Pista 1</summary>

typeof permite distinguir number

</details>

<details>
<summary>Pista 2</summary>

Qué pasa al doblar "No recorrida"?

</details>

<details>
<summary>Pista 3</summary>

Primero número, luego null, finalmente texto

</details>

<details>
<summary>Pista 4</summary>

if (typeof distancia === "number") ...

</details>

## Difícil

<details>
<summary>Pista 1</summary>

Recuerda que el cero es un dato numérico y que la primera condición verdadera decide la rama que se ejecuta.

</details>

<details>
<summary>Pista 2</summary>

Con contador = 0, qué ocurre en la primera comparación y se llega a la segunda?

</details>

<details>
<summary>Pista 3</summary>

Compara el orden de las condiciones con la tabla de 0,8, texto y null. Conserva las ramas cuyo comportamiento ya es válido.

</details>

<details>
<summary>Pista 4</summary>

Identifica qué condición trata cero de manera especial y qué otra puede reconocer todos los números, dejándote decidir cuál conservar.

</details>
