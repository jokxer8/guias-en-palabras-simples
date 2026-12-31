# Pistas · 16 · Práctica intermedia: agrupación y modelo

[Regresa al enunciado](../capitulos/16-practica-intermedia-agrupacion-y-modelo.md) · [Rectifica después del intento](16-rectifica-tu-solucion.md)

Abre una pista a la vez y registra la última que necesitaste.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Cada documento aporta una unidad al contador, incluso unidades 0.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué zonas empatan y cómo se desempata?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Agrupa antes de ordenar; usa dos campos de orden.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

{$group:{_id:'$zona',total:{$sum:'$unidades'},n:{$sum:___}}}; {$sort:{total:-1,_id:___}}

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

Una referencia guarda identidad, no copia el nombre.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué dato es común a L1 y L2?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Comprueba el número de documentos a modificar en cada alternativa.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

autor {_id: ___, nombre: ___}; libro {_id: ___, autorId: ___}

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

El cliente recibe error pero las operaciones previas pueden quedar.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Cuál registro viene antes del duplicado?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Lee IDs 40,41,42 antes de decidir qué falta.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Ordenado: éxito ___; error ___; no intentado ___; reintento solo ___.

</details>
