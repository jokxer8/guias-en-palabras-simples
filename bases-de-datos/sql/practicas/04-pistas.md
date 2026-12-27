# 04 · Pistas

[Volver al capítulo](../capitulos/04-agrupa-y-filtra-grupos.md)

Conserva solo las salas con dos mediciones numéricas y no cambies el filtro de estado.

**Pista:** Compara COUNT(*) con COUNT(minutos).

[Rectifica tu solución](./04-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

COUNT(*) cuenta filas; COUNT(columna) omite NULL; HAVING decide qué grupos sobreviven después de agrupar.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

El registro pendiente de 99 minutos cuenta para el resumen de realizadas? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Cuenta filas realizadas por sala, incluyendo las sin duración. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE estado antes de GROUP BY. Completa solo los nombres y valores del caso.
- Intermedia: HAVING COUNT(minutos) tras agrupar. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar COUNT(*) y COUNT(minutos). Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
