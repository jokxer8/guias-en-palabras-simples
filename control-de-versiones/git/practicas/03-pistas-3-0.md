# Pistas · Capítulo 03

[Volver al capítulo](../capitulos/03-ignora-archivos-generados.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

Ignorar no es borrar; solo decide si Git sigue un archivo nuevo.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué ruta empieza por temporal en la raíz?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Lista ambos archivos en editor y consulta status; contrasta con regla.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

Completa una regla de .gitignore para la carpeta temporal desde la raíz: /…/ . Verifica con una consulta de estado qué queda fuera.

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

La barra inicial ancla la regla en la raíz.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Cuál informe.txt vive dentro de /salida/?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Dibuja rutas salida/informe.txt e informe.txt raíz; compara estado.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

Completa la regla para excluir la carpeta de resultados desde la raíz; contrasta el estado de los dos archivos sin eliminarlos.

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

.gitignore no deshace seguimiento previo.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

El informe ya aparece en historial antes de añadir regla?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Registra status antes y después de regla y consulta historial del archivo.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git status --short; git log --oneline -- informe.txt

</details>
