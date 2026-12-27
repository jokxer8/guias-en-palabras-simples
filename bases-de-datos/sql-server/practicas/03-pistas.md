# Pistas · 03 · Consulta con alias, orden y paginación

[Regresa al enunciado](../capitulos/03-consultas-alias-orden-y-paginacion.md) · [Rectifica después del intento](03-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

ORDER BY precio,id desempata

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filas pasan <=25?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra y ordena antes de cortar

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE precio<=25 ORDER BY precio,___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

FETCH NEXT fija tamaño

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué IDs ya mostró primera página?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Usa mismo orden y offsets0,2

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): OFFSET ___ ROWS FETCH NEXT 2 ROWS ONLY

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Precio empatado requiere ID

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa si se omite el segundo criterio?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Coteja unión de ambas páginas con cuatro filas completas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ... ORDER BY precio,id OFFSET ...

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. El tamaño de página es 2, por lo que debes saltar dos filas para pasar a la segunda página.
2. Conserva `ORDER BY precio_lista, v.id` para no cambiar la secuencia.
3. Cuenta cuántas piezas cumplen el presupuesto antes de dividirlas en páginas.

</details>
