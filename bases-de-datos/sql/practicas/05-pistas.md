# Pistas · 05 · Combina y compara conjuntos

[Regresa al enunciado](../capitulos/05-combina-conjuntos.md) · [Rectifica después del intento](05-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

INTERSECT compara conjuntos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

A1 aparece en tarde?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Marca B2,C3,D4 por presencia en ambas listas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT codigo FROM manana ___ SELECT codigo FROM tarde

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

EXCEPT tiene dirección

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué código solo está en mañana?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Haz lista exclusiva y cuenta todas las menciones repetidas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ... EXCEPT ... y ... UNION ___ ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

INTERSECT conmuta pero EXCEPT no

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa al invertir A y B?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara conjuntos de ambos sentidos, no el orden físico

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT codigo FROM tarde EXCEPT SELECT ... FROM manana

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Encuentra lo exclusivo del turno de la tarde.

**Pista:** EXCEPT no es simétrico: el orden de las consultas importa.

</details>
