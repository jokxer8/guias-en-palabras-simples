# 05 · Pistas

## Pistas para los tres retos 3.0

Abre una sola pista, intenta de nuevo y registra el nivel de ayuda utilizado.

<details>
<summary>Pista 1 · recupera lo conocido</summary>

Qué diferencia hay entre coincidencia y modificación?

</details>

<details>
<summary>Pista 2 · formula las preguntas</summary>

Para el reto fácil, identifica qué datos son entradas, qué parte debe permanecer igual y qué condición determina el resultado. Para el intermedio, qué comparación entre dos casos te permitirá comprobarlo? Para el difícil, qué caso límite debes rechazar o distinguir del normal?

</details>

<details>
<summary>Pista 3 · organiza las piezas</summary>

Separa en tu hoja de trabajo las entradas de los tres retos, la regla y la observación; marca los requisitos antes de actuar. upsert true permite insertar si no coincide; $setOnInsert solo se aplica al insertar; deleteOne borra una coincidencia; usa exclusivamente ID confirmado en colección nueva.

</details>

<details>
<summary>Pista 4 · estructura parcial</summary>

Pseudocódigo o plan: preparar datos ficticios → registrar predicción → aplicar solo la regla del capítulo → leer estado/salida → comparar con la evidencia anterior. Para fácil, una sola ejecución; para intermedio, repite cambiando una condición; para difícil, añade el caso límite y comprueba el dato que no debe cambiar.

</details>

No consultes la [rectificación](./05-rectifica-tu-solucion.md) antes de tu intento.

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Capítulo 05](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Capítulos](../capitulos/README.md)

- Usa el mismo identificador en ambas operaciones de 502. Coloca el nombre de sala dentro de `$setOnInsert` y la disponibilidad dentro de `$set`.
- Predice cuándo debes recibir upsertedCount 1 y cuándo matchedCount 1.
- Revisa el resultado de una lectura antes de eliminar y comprueba la otra ficha después.

**Resultados esperados; ejecución pendiente.**

</details>
