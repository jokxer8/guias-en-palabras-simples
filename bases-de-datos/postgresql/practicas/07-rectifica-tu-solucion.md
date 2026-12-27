# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-organiza-consultas-con-cte-y-ventanas.md) · [Pistas](./07-pistas.md)

Añade `, ordenadas AS (SELECT id,zona,monto, ROW_NUMBER() OVER (PARTITION BY zona ORDER BY monto DESC,id) AS posicion FROM ventas)` después de la primera CTE y consulta `SELECT id,zona,monto FROM ordenadas WHERE posicion=1 ORDER BY zona;`. Salen los IDs 2 y 3.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Norte: 2,4,1 con posiciones 1,2,3; Sur 5,3.
- **Intermedia:** CTE con ranking y WHERE posicion=1 devuelve 2 y 5.
- **Difícil:** ASC devuelve 1 y 3; cada grupo se numera a partir de las filas disponibles.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
