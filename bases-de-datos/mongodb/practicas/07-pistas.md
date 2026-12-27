# Pistas · 07 · Agrupa mediante etapas

[Regresa al enunciado](../capitulos/07-agrupa-mediante-etapas.md) · [Rectifica después del intento](07-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

$sum agrega cantidades

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál total de Norte2 y3?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa por sala y suma campo de ventas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`{$group:{_id:'$___',total:{$sum:'$___'}}}`: decide campo de agrupación y de importe.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

$match se aplica antes de agrupar

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pago queda pendiente?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra estado pagado, suma y cuenta por sala

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): [{$match:{estado:'pagado'}},{$group:{...}}]

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

$sort desempata con segundo campo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué grupos empatan después del nuevo pago?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Ordena total y sala y compara consulta completa

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`{$sort:{total:___,_id:___}}`: elige las dos direcciones y verifica el empate con los documentos dados.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Volver al capítulo](../capitulos/07-agrupa-mediante-etapas.md)

1. Filtra estado devuelto antes de agrupar.
2. Agrupa por sala y suma libros y registros.
3. Ordena ascendente por el total.

</details>
