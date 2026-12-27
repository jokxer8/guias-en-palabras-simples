# Pistas · Capítulo 09

[Volver al capítulo](../capitulos/09-leer-un-error-en-actions.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

Lee primera causa, luego consecuencias.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

En qué paso dice «archivo no existe»?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Ordena: localizar archivo → error → paso siguiente omitido.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

Localiza el primer paso con estado no exitoso; completa nombre …, estado …, consecuencia para otro paso … .

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Permiso denegado indica acceso, no resultado incorrecto de la prueba.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

La comprobación llegó a arrancar?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Separa preparación Fallo de prueba no iniciada; consulta permiso autorizado.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

Estado de preparación …; dato que lo respalda …; estado de prueba … . No conviertas la ausencia de ejecución en un resultado de la prueba.

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

Cada run necesita su propia causa y alcance.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Qué evidencia tiene el segundo que no tiene el primero?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Maqueta A: checkout Failure, test Skipped; B: checkout Success, test Failure «dato vacío».

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

A no llegó a validar; B validó regla y ...

</details>
