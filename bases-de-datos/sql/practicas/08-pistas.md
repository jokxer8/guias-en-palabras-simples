# Pistas · 08 · Crea y puebla tablas de práctica

[Regresa al enunciado](../capitulos/08-crea-y-puebla-tablas-de-practica.md) · [Rectifica después del intento](08-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

PRIMARY KEY distingue filas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué nombre no puede faltar?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Inserta 1 Martillo y 2 Llave y comprueba ambas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): CREATE TEMP TABLE herramientas(id INTEGER PRIMARY KEY,nombre TEXT ___)

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

ALTER agrega columna

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué estante tienen 1 y 2 al omitirlo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrega estante, registra 3 Lima C y comprueba ausentes

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ALTER TABLE herramientas ADD COLUMN estante ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Restricciones rechazan entradas inválidas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ocurre al repetir ID1 y al omitir nombre?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Realiza intentos separados en copia y lee tres válidas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): INSERT INTO herramientas ... VALUES(1, ...); otro con nombre NULL

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Incluye `ubicacion` en la lista de columnas de la fila nueva. Reutiliza `IS NOT NULL` del capítulo 02 para preguntar cuáles tienen dato.

 ·

</details>
