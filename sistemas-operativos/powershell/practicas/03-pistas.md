# 03 · Pistas para revisar un intervalo

## Pistas para los tres retos 3.0

Abre una sola pista, intenta de nuevo y registra el nivel de ayuda utilizado.

<details>
<summary>Pista 1 · recupera lo conocido</summary>

Qué tipo corresponde a una cantidad? Qué significa True?

</details>

<details>
<summary>Pista 2 · formula las preguntas</summary>

Para el reto fácil, identifica qué datos son entradas, qué parte debe permanecer igual y qué condición determina el resultado. Para el intermedio, qué comparación entre dos casos te permitirá comprobarlo? Para el difícil, qué caso límite debes rechazar o distinguir del normal?

</details>

<details>
<summary>Pista 3 · organiza las piezas</summary>

Separa en tu hoja de trabajo las entradas de los tres retos, la regla y la observación; marca los requisitos antes de actuar. @() crea una colección; [] define tipo de elementos; foreach recorre; -gt, -ge, -le y -eq comparan; -and exige ambos límites y ++ suma uno.

</details>

<details>
<summary>Pista 4 · estructura parcial</summary>

Pseudocódigo o plan: preparar datos ficticios → registrar predicción → aplicar solo la regla del capítulo → leer estado/salida → comparar con la evidencia anterior. Para fácil, una sola ejecución; para intermedio, repite cambiando una condición; para difícil, añade el caso límite y comprueba el dato que no debe cambiar.

</details>

No consultes la [rectificación](./03-rectifica-tu-solucion.md) antes de tu intento.

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Capítulo](../capitulos/03-compara-colecciones-y-toma-decisiones.md) · [Solución](03-rectifica-tu-solucion.md)

1. Compara cada tamaño con el mínimo usando `-ge` y con el máximo usando `-le`.
2. Une ambas comparaciones con `-and`. Usa paréntesis alrededor de cada comparación al redactar la condición.
3. Suma uno al contador y muestra el tamaño solo dentro del bloque que se cumple.
4. Revisa los dos bordes: 5 y 8 deben aparecer; 0 y 9, no.

</details>
