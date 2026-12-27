# 04 · Pistas progresivas

[Capítulo](../capitulos/04-decisiones-y-arreglos.md) · [Rectificación](04-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Segundo valor

<details>
<summary>Pista 1</summary>

El segundo valor es 1 en posiciones de usuario 1–3.

</details>

<details>
<summary>Pista 2</summary>

Cumple 1 el mínimo 3?

</details>

<details>
<summary>Pista 3</summary>

El arreglo declarado Dim cajas(1 To 3) usa posiciones 1 a 3.

</details>

<details>
<summary>Pista 4</summary>

Comprueba la posición y aplica If valor >= minimo Then ... Else ... End If.

</details>

## Intermedia · Límites

<details>
<summary>Pista 1</summary>

Dim cajas(1 To 3) declara explícitamente límites inferior y superior.

</details>

<details>
<summary>Pista 2</summary>

Qué ocurre con 0 y 4 si solo hay tres posiciones?

</details>

<details>
<summary>Pista 3</summary>

Primero descarta posición fuera de LBound y UBound; solo entonces obtén cajas(indice).

</details>

<details>
<summary>Pista 4</summary>

Coloca el acceso únicamente dentro de la rama válida.

</details>

## Difícil · Inclusión

<details>
<summary>Pista 1</summary>

Desde 2 incluye 2, no solo mayores.

</details>

<details>
<summary>Pista 2</summary>

Qué estado corresponde a los tres valores 0,5,2?

</details>

<details>
<summary>Pista 3</summary>

Traza posición 1→0, 2→5, 3→2; -1 no se lee.

</details>

<details>
<summary>Pista 4</summary>

Dentro de rama válida usa >= 2; otra rama avisa inválida.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Capítulo](../capitulos/04-decisiones-y-arreglos.md) · [Índice](../capitulos/README.md)

Intenta resolverlo antes de mirar la solución.

Declara el arreglo de 1 a 3 y asigna los tres valores. Evalúa primero LBound y UBound. No uses el índice para leer el valor hasta después de comprobarlo; el mínimo exacto no es menor que sí mismo.

[Rectifica tu solución](./04-rectifica-tu-solucion.md)

</details>
