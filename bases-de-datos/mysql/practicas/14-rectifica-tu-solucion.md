# 14 · Rectifica tu solución

[← Capítulo](../capitulos/14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md) · [Pistas](14-pistas.md)

Después de preparar el caso de práctica como indica el capítulo, compara tus consultas con esta propuesta:

```sql
INSERT INTO pedidos VALUES (4,'2026-12-02 03:59:00',10.00),(5,'2026-12-02 04:00:00',15.00);
SELECT DATE(CONVERT_TZ(instante_utc,'+00:00','-04:00')) AS dia_local,COUNT(*) AS cantidad,SUM(total) AS importe
FROM pedidos GROUP BY dia_local ORDER BY dia_local;
SELECT DATE(CONVERT_TZ(instante_utc,'+00:00','+02:00')) AS dia_local,COUNT(*) AS cantidad,SUM(total) AS importe
FROM pedidos GROUP BY dia_local ORDER BY dia_local;
SELECT COUNT(*),SUM(total) FROM pedidos;
```

UTC−04: 30/11 1/25.00, 01/12 3/110.00, 02/12 1/15.00. UTC+02: 01/12 3/125.00, 02/12 2/25.00. Ambos suman cinco pedidos y 150.00. Los importes no cambian; cambia su agrupación temporal.

Explica el resultado con tus palabras y guarda la evidencia. Los resultados son esperados; no se certificó ejecución en servidor.
