# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-organiza-consultas-con-cte-y-ventanas.md) · [Pistas](./07-pistas.md)

Añade `, ordenadas AS (SELECT id,zona,monto, ROW_NUMBER() OVER (PARTITION BY zona ORDER BY monto DESC,id) AS posicion FROM ventas)` después de la primera CTE y consulta `SELECT id,zona,monto FROM ordenadas WHERE posicion=1 ORDER BY zona;`. Salen los IDs 2 y 3.
