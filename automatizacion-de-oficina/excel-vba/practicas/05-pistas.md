# 05 · Pistas

## Pistas para los tres retos 3.0

Abre una sola pista, intenta de nuevo y registra el nivel de ayuda utilizado.

<details>
<summary>Pista 1 · recupera lo conocido</summary>

Cómo lees una celda? Qué diferencia hay entre rango y cantidad?

</details>

<details>
<summary>Pista 2 · formula las preguntas</summary>

Para el reto fácil, identifica qué datos son entradas, qué parte debe permanecer igual y qué condición determina el resultado. Para el intermedio, qué comparación entre dos casos te permitirá comprobarlo? Para el difícil, qué caso límite debes rechazar o distinguir del normal?

</details>

<details>
<summary>Pista 3 · organiza las piezas</summary>

Separa en tu hoja de trabajo las entradas de los tres retos, la regla y la observación; marca los requisitos antes de actuar. Cells(Rows.Count,1).End(xlUp).Row localiza última fila usada en columna A; For ... Next recorre; Len o condición evita contar vacíos; encabezado no cuenta.

</details>

<details>
<summary>Pista 4 · estructura parcial</summary>

Pseudocódigo o plan: preparar datos ficticios → registrar predicción → aplicar solo la regla del capítulo → leer estado/salida → comparar con la evidencia anterior. Para fácil, una sola ejecución; para intermedio, repite cambiando una condición; para difícil, añade el caso límite y comprueba el dato que no debe cambiar.

</details>

No consultes la [rectificación](./05-rectifica-tu-solucion.md) antes de tu intento.

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Volver al capítulo](../capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md) · [Solución](05-rectifica-tu-solucion.md)

- Selecciona la hoja Entregas de forma explícita.
- Última fila ocupada no equivale al número de registros.
- Dentro del bucle cuenta solo las celdas no vacías; no cuentes el título.

</details>
