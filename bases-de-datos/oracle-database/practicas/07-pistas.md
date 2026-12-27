# 07 · Pistas

## Pistas para los tres retos 3.0

Abre una sola pista, intenta de nuevo y registra el nivel de ayuda utilizado.

<details>
<summary>Pista 1 · recupera lo conocido</summary>

Qué conserva COMMIT? Cómo limitas actualización a ID?

</details>

<details>
<summary>Pista 2 · formula las preguntas</summary>

Para el reto fácil, identifica qué datos son entradas, qué parte debe permanecer igual y qué condición determina el resultado. Para el intermedio, qué comparación entre dos casos te permitirá comprobarlo? Para el difícil, qué caso límite debes rechazar o distinguir del normal?

</details>

<details>
<summary>Pista 3 · organiza las piezas</summary>

Separa en tu hoja de trabajo las entradas de los tres retos, la regla y la observación; marca los requisitos antes de actuar. UPDATE cambia filas, DELETE retira filas, SAVEPOINT crea marca, ROLLBACK TO vuelve a marca y ROLLBACK revierte transacción no confirmada. Desactiva autocommit en laboratorio; DDL puede confirmar.

</details>

<details>
<summary>Pista 4 · estructura parcial</summary>

Pseudocódigo o plan: preparar datos ficticios → registrar predicción → aplicar solo la regla del capítulo → leer estado/salida → comparar con la evidencia anterior. Para fácil, una sola ejecución; para intermedio, repite cambiando una condición; para difícil, añade el caso límite y comprueba el dato que no debe cambiar.

</details>

No consultes la [rectificación](./07-rectifica-tu-solucion.md) antes de tu intento.

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Volver al capítulo](../capitulos/07-operaciones-de-filas-y-transacciones.md)

1. Crea la tabla solo en un esquema desechable y en sesión nueva con autocommit desactivado.
2. Confirma las filas originales antes de modificar.
3. Deshacer hasta la marca no es lo mismo que deshacer toda la transacción.

</details>
