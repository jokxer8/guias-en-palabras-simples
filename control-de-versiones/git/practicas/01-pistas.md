# Pistas · Capítulo 01

[Volver al capítulo](../capitulos/01-primer-historial-local.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

Guardar el archivo y registrar una versión son actos distintos.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Has preparado la lista antes de registrar?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Consulta status antes y después de add; después consulta log.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git status --short; git add lista.txt; git commit -m '...'; git log -1 --oneline

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Git prepara las rutas que eliges.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué archivo debe aparecer en el único commit?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Consulta estado antes y tras preparar agenda; recuerda que borrador debe quedar sin seguimiento.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git add agenda.txt; git status --short; git commit -m '...'; git status --short

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

Editar de nuevo no modifica un commit anterior.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué mensaje distingue primer registro de segundo?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Traza preparación/commit, nueva edición y segunda preparación; mira dos entradas de log.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git log --oneline; git status --short; distingue mensaje inicial y nueva línea.

</details>
