# Pistas · 06 · Resume pedidos sin ocultar clientes

[Regresa al enunciado](../capitulos/06-resume-pedidos-y-clientes.md) · [Rectifica después del intento](06-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

LEFT JOIN conserva clientes

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Noa tiene pedido?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta p.id por cliente, no fila de relleno

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): COUNT(p.id) ... GROUP BY cliente

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

HAVING cuenta grupo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué clientes llegan a dos pedidos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Suma importes y cuenta las filas reales por cada uno

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): HAVING COUNT(p.id) >= ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT(*) puede contar una fila sin pedido

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué valor correcto tienen Ana y Noa?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara total de pedidos con suma agrupada, no de clientes

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Completa dos expresiones `COUNT(___)` sobre la relación izquierda: una cuenta filas y otra pedidos reales. Contrasta un cliente sin pedidos con el total global.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Muestra únicamente clientes con al menos dos pedidos.

**Pista:** La condición compara un total por grupo, así que va en HAVING.

</details>
