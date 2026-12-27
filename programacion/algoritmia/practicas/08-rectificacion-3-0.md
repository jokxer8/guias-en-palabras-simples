# Rectifica tu solución · Capítulo 08

[Volver al capítulo](../capitulos/08-prueba-la-busqueda-binaria-con-datos-ordenados.md)

Consulta después de intentar. Las comprobaciones descritas son resultados modelo; no representan ejecución individual.

## Fácil · reconoce

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Centro 2, valor 9, hallazgo inmediato. Si devuelves 9 en lugar de 2 confundes dato con índice. Repite objetivo 2.

</details>

## Intermedia · transfiere

<details>
<summary>Ver razonamiento, error y comprobación</summary>

8: c2=9, c0=2, c1=5, ausencia −1. 20: c2=9,c3=12,c4=20→4. []→−1 sin acceso. Repite 5 y 1.

</details>

## Difícil · decide

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Binaria no es válida sin orden; lineal 9→índice 2 conserva original. Una copia ordenada sí sirve, pero su índice no equivale al original. Repite 5 y 10.

</details>
