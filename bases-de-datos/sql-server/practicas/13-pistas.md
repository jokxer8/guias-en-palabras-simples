# Pistas · 13 · Práctica fácil: consulta el catálogo

[Regresa al enunciado](../capitulos/13-practica-facil-consulta-el-catalogo.md) · [Rectifica después del intento](13-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

<5 es límite exclusivo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cable5 pertenece a cuál grupo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra menores a cinco y compara fusible0

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE unidades < ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT cuenta filas, SUM unidades

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántos tipos de pieza hay?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Calcula ambas métricas sin filtro

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT COUNT(___), SUM(___) FROM piezas`: decide qué cuenta piezas y qué suma unidades.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Comparaciones complementarias

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Dónde quedan exactamente cinco?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta grupos <5 y >=5 y total cuatro

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE unidades ___ 5` y `WHERE unidades ___ 5`: decide operadores complementarios y comprueba que ningún ID pertenece a los dos grupos.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/13-practica-facil-consulta-el-catalogo.md)

La condición no incluye 3. El total sin filtro usa todas las filas. Para el repaso, vuelve al capítulo correspondiente y señala qué resultado mostraría que funciona.

Anota tu predicción antes de consultar la [solución](13-rectifica-tu-solucion.md).

</details>
