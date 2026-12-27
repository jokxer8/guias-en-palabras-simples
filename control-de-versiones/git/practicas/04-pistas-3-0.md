# Pistas · Capítulo 04

[Volver al capítulo](../capitulos/04-crea-una-rama-local.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

Una rama es un nombre que apunta a un registro.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

En qué nombre estás antes y después de abrir ensayo?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Consulta rama actual y estado al crear y regresar.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git switch -c ensayo; git branch --show-current; git switch nombre-base

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Registrar en una rama avanza esa rama, no todas.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Dónde debería aparecer Agenda?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Registra en rama de ensayo, vuelve con estado seguro a base y lee archivo e historial.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git switch -c ensayo; editar, add, commit; git switch base...

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

Cambiar rama no es guardar cambios pendientes.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

El cambio aparece en log o únicamente en status?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Antes de cambiar, inspecciona status y diff; no descartes. Compara historial por rama.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git status --short; git diff; git log --oneline

</details>
