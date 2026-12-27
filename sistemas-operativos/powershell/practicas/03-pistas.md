# 03 · Pistas progresivas

[Capítulo](../capitulos/03-compara-colecciones-y-toma-decisiones.md) · [Rectificación](03-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Estrictamente mayor

<details>
<summary>Pista 1</summary>

-gt excluye igualdad.

</details>

<details>
<summary>Pista 2</summary>

Cuál de 0,4,6 supera 4?

</details>

<details>
<summary>Pista 3</summary>

Marca falso,falso,verdadero antes de contar.

</details>

<details>
<summary>Pista 4</summary>

Recorre o filtra con condición $_ -gt 4 y cuenta.

</details>

## Intermedia · Intervalo

<details>
<summary>Pista 1</summary>

-ge y -le incluyen extremos; ambas deben cumplirse.

</details>

<details>
<summary>Pista 2</summary>

5 y 8 entran en intervalo?

</details>

<details>
<summary>Pista 3</summary>

Traza 2 no,5 sí,7 sí,8 sí,10 no.

</details>

<details>
<summary>Pista 4</summary>

Usa condición compuesta con -and y guarda coincidencias.

</details>

## Difícil · Partición

<details>
<summary>Pista 1</summary>

Cada tamaño cumple exactamente una de dos clases.

</details>

<details>
<summary>Pista 2</summary>

Cuáles están por debajo de 5 y cuáles desde 5?

</details>

<details>
<summary>Pista 3</summary>

Traza pertenencia de cada dato y qué ocurre con lista vacía.

</details>

<details>
<summary>Pista 4</summary>

Inicia contadores a 0; si <5 aumenta uno, si no otro; usa nueva lista vacía.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Capítulo](../capitulos/03-compara-colecciones-y-toma-decisiones.md) · [Solución](03-rectifica-tu-solucion.md)

1. Compara cada tamaño con el mínimo usando `-ge` y con el máximo usando `-le`.
2. Une ambas comparaciones con `-and`. Usa paréntesis alrededor de cada comparación al redactar la condición.
3. Suma uno al contador y muestra el tamaño solo dentro del bloque que se cumple.
4. Revisa los dos bordes: 5 y 8 deben aparecer; 0 y 9, no.

</details>
