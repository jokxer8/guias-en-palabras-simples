# Pistas · 02 · Nombra columnas y entiende los tipos y NULL

[Regresa al enunciado](../capitulos/02-nombra-columnas-tipos-y-null.md) · [Rectifica después del intento](02-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

El cero es valor

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué códigos tienen cero conocido?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Separa ceros de NULL y ordena texto

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE revisiones ___ 0

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

NULL se comprueba con IS

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

007 puede tener valor aunque empiece en cero?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Haz dos listados por presencia y coteja códigos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE revisiones IS ___ / IS NOT ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

= NULL nunca es verdadero

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántos registros cubren ambos grupos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta conteos, confirma que 007 y 009 conservan formato

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Cuenta las filas de los dos listados: ___ ausentes + ___ presentes = 5. No necesitas COUNT hasta el capítulo 04.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Para un conteo conocido puedes comparar con un número. Para averiguar si falta el valor, usa `IS NULL`.

Predice las filas antes de ejecutar la consulta.

</details>
