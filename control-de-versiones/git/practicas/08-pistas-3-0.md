# Pistas · Capítulo 08

[Volver al capítulo](../capitulos/08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

fetch descarga referencias y objetos; no integra en tu rama.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Después de fetch, qué lectura usa la rama local y qué lectura la referencia remota?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Compara texto y log de local y remoto; registra antes/después.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git fetch; consulta log de rama y origin/rama; leer archivo local

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

El conteo 0 y 2 indica dos cambios exclusivos del remoto según orden de comparación.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Tienes commits locales exclusivos?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Lee diferencia y mensajes de los dos antes de integrar.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

Completa `git log HEAD..…` y una comparación de los dos extremos. Elige qué referencia remota contrastar y decide si se permite avanzar.

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

Con 1 y 1 hay cambios exclusivos a ambos lados.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué referencia cambió con fetch y cuál no se movió?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Dibuja dos hijos de un ancestro y conserva sus IDs.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

comparar HEAD...origin/main; probar solo ff-only en maqueta...

</details>
