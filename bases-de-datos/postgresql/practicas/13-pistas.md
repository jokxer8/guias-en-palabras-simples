# Pistas · 13 · Práctica fácil: consulta una estación

[Regresa al enunciado](../capitulos/13-practica-facil-consulta-una-estacion.md) · [Rectifica después del intento](13-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Filtro positivo excluye cero

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué estación está sin bicis?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Ordena quienes tengan bicicletas de menor a mayor

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE bicis ___ 0 ORDER BY bicis`: decide el operador que conserva disponibilidad positiva.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

>= incluye límite

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué estaciones tienen al menos2?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta ese grupo con suma de todas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE bicis >= ___; SELECT SUM(bicis) ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT no suma bicicletas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántas estaciones hay realmente?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Separa conteo positivas y cero, compara global

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Prepara tres valores: `COUNT(*)` con condición ___, con su complemento ___ y sin condición. Decide dónde comparar `SUM(bicis)` y por qué.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/13-practica-facil-consulta-una-estacion.md)

Filtra con `> 1` y usa SUM para sumar. Para repasar conceptos, visita los capítulos del índice: registra una comprobación por cada punto, aunque sea una decisión documentada.

Anota tu predicción antes de consultar la [solución](13-rectifica-tu-solucion.md).

</details>
