# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-esquemas-claves-y-numeracion.md) · [Volver a las pistas](./05-pistas.md)

`SELECT comprobante, COUNT(*) AS usos FROM dbo.OrdenGuia05 GROUP BY comprobante HAVING COUNT(*) > 1;` → cero filas.
