# Pistas · 03 · Ordena y filtra resultados

[Regresa al enunciado](../capitulos/03-ordena-y-filtra-resultados.md) · [Rectifica después del intento](03-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

AND exige ambas condiciones

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

ID6 cocina/3 cumple el límite?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Descarta tema distinto y días superiores a 3

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE tema='cocina' AND dias ___ 3

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

BETWEEN incluye extremos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cómo desempatar IDs 1 y 3 de plazo2?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra dos temas y extremos2/5, ordénalos después

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE tema IN (...) AND dias BETWEEN ___ AND ___ ORDER BY dias,id DESC

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

NULL no implica plazo0

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué hacer con ID5?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Separa fechas desconocidas y urgentes, comprueba que no coincidan

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE dias IS ___ para el informe alterno

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Aplica `DESC` al identificador, no a los días. `BETWEEN` incluye ambos extremos.

Predice las filas antes de ejecutar la consulta.

</details>
