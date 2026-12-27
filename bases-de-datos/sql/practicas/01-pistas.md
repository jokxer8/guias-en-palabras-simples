# Pistas · 01 · Elige columnas de una tabla

[Regresa al enunciado](../capitulos/01-elige-columnas-de-una-tabla.md) · [Rectifica después del intento](01-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

SELECT elige columnas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál columna permite ordenar sin mostrarla?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Predice tres títulos según id 1,2,3

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ___ FROM libros ORDER BY ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

DESC invierte el orden

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Disponibilidad debe aparecer antes o después del título?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara encabezados y orden 3,2,1

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ___,___ FROM libros ORDER BY id ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Proyección no borra columnas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cómo comparar los dos informes sin incluir idénticas columnas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Usa mismo orden por id y coteja tres filas y tabla original

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT id,___ FROM libros ORDER BY id DESC; segunda consulta elige otros dos atributos

</details>
