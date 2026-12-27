# Rectifica tu solución · Capítulo 04

[Volver al capítulo](../capitulos/04-encuentra-el-mayor-valor-de-una-lista.md)

Consulta después de intentar. Las comprobaciones descritas son resultados modelo; no representan ejecución individual.

## Fácil · reconoce

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Estados -9,-2,-2; -7 no supera -2. Iniciar en cero inventaría un valor. Repite con [-10,-3,-15].

</details>

## Intermedia · transfiere

<details>
<summary>Ver razonamiento, error y comprobación</summary>

[5,5,1]→5, [8]→8, []→sin máximo. El empate no obliga a actualizar si solo importa valor; no uses cero para ausencia. Repite con [2,2], [-1], [].

</details>

## Difícil · decide

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Inicializar en 0 es el fallo: ninguna comparación lo cambia. Primer elemento: [-4,-6]→-4; [1,5]→5; []→ausencia sin leer índice. Repite [-20,-10] y [].

</details>
