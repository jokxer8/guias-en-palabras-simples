# Pistas · Capítulo 06

[Volver al capítulo](../capitulos/06-revierte-un-cambio-ya-registrado.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

revert crea un registro que invierte el cambio anterior.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué registra HEAD tras introducir la línea errónea?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Consulta log antes y después y lee archivo.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

`git revert …`; determina qué referencia identifica el último cambio no aprobado y conserva el historial como prueba.

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Identificador permite escoger registro sin depender del último.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Cuál commit introdujo el primer cambio?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Anota hashes de ambos, revisa qué líneas afectan y elige primero.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

Consulta primero el historial, identifica el commit que introduce el error y completa `git revert …`; verifica qué texto debe conservarse.

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

Revert intenta invertir un parche en el contenido actual.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué texto cambió el segundo commit sobre el mismo lugar?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Compara contenido antes de error, tras error y tras nuevo cambio antes de decidir.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

consulta git show del commit; ante conflicto, detente y revisa acuerdo...

</details>
