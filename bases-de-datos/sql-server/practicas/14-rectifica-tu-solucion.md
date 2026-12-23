# 14 · Rectifica tu solución

[Capítulo](../capitulos/14-practica-intermedia-reporte-de-movimientos.md) · [Pistas](14-pistas.md)

```sql
CREATE TABLE #piezas (id int PRIMARY KEY, nombre nvarchar(40));
CREATE TABLE #movimientos (pieza int, cantidad int);
INSERT INTO #piezas VALUES (1,N'arandela'),(2,N'tuerca'),(3,N'tornillo');
INSERT INTO #movimientos VALUES (1,10),(1,-4),(1,-2),(2,7),(2,-1);
SELECT p.nombre, SUM(CASE WHEN m.cantidad > 0 THEN m.cantidad ELSE 0 END) AS entradas,
 SUM(CASE WHEN m.cantidad < 0 THEN -m.cantidad ELSE 0 END) AS salidas,
 COALESCE(SUM(m.cantidad),0) AS neto
FROM #piezas AS p LEFT JOIN #movimientos AS m ON p.id=m.pieza
GROUP BY p.id,p.nombre ORDER BY p.id;
SELECT SUM(cantidad) AS neto_general FROM #movimientos;
```
Arandela: entradas 10, salidas 6, neto 4; tuerca: 7, 1, 6; tornillo: 0, 0, 0. Arandela tiene más salidas; el neto general es 10. INNER JOIN excluiría tornillo y ocultaría una pieza del catálogo.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.
