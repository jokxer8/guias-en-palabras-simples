# Pistas · 14

## Pistas para los tres retos 3.0

Abre una sola pista, intenta de nuevo y registra el nivel de ayuda utilizado.

<details>
<summary>Pista 1 · recupera lo conocido</summary>

Recuerda WhatIf, CSV y detección de errores.

</details>

<details>
<summary>Pista 2 · formula las preguntas</summary>

Para el reto fácil, identifica qué datos son entradas, qué parte debe permanecer igual y qué condición determina el resultado. Para el intermedio, qué comparación entre dos casos te permitirá comprobarlo? Para el difícil, qué caso límite debes rechazar o distinguir del normal?

</details>

<details>
<summary>Pista 3 · organiza las piezas</summary>

Separa en tu hoja de trabajo las entradas de los tres retos, la regla y la observación; marca los requisitos antes de actuar. CmdletBinding(SupportsShouldProcess) habilita previsualización; ShouldProcess protege escritura; Pester describe casos de prueba, no valida por tener instalación; destino ya existente se protege.

</details>

<details>
<summary>Pista 4 · estructura parcial</summary>

Pseudocódigo o plan: preparar datos ficticios → registrar predicción → aplicar solo la regla del capítulo → leer estado/salida → comparar con la evidencia anterior. Para fácil, una sola ejecución; para intermedio, repite cambiando una condición; para difícil, añade el caso límite y comprueba el dato que no debe cambiar.

</details>

No consultes la [rectificación](./14-rectifica-tu-solucion.md) antes de tu intento.

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al enunciado](../capitulos/14-practica-avanzada-comando-de-revision-auditable.md)

1. Cambia solo la lista de propiedades a Name,Length,Extension, no la lógica de seguridad.
2. Prueba primero WhatIf con un archivo de salida inexistente; comprueba existencia con Test-Path.
3. Evita reutilizar rutas de salida entre casos distintos; emplea TestDrive: en Pester.
4. Comprueba errores y no sobrescritura, no solo un mensaje de éxito. Registra la versión real y resultados.

</details>
