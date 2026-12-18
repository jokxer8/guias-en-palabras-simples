# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-tablas-texto-y-null.md) · [Volver a las pistas](./04-pistas.md)

`SELECT id FROM solicitudes_practica WHERE NULLIF(btrim(nombre), '') IS NULL ORDER BY id;` → 2, 3.
