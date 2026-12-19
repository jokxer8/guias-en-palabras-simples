# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-convierte-json-y-xml-en-filas.md) · [Pistas](./07-pistas.md)

`SELECT SUM(total) AS total FROM OPENJSON(@j) WITH (total decimal(8,2) '$.total');` devuelve 20.00.
