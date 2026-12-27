# Pistas · Capítulo 02

[Volver al capítulo](../capitulos/02-compara-tus-cambios.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

diff normal muestra trabajo respecto a selección.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Papel se ha preparado o solo editado?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Consulta diff normal y staged sin ejecutar add.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git diff -- tareas.txt; git diff --staged -- tareas.txt

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Selección y archivo actual pueden tener dos contenidos distintos.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué edición quedó preparada antes de añadir Lápiz?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Registra el estado en tres columnas: historial, selección, trabajo.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

diff normal = trabajo menos selección; staged = selección menos historial.

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

commit guarda selección, no las ediciones posteriores.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Papel aparece en staged sin Lápiz?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Comprueba diff staged antes de commit y normal después.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git diff --staged; git commit -m 'Añade Papel'; git log -2 --oneline; git diff

</details>
