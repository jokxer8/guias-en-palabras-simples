# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-lee-y-resume-atributos-jsonb.md) · [Pistas](./06-pistas.md)

`SELECT COUNT(*) FROM eventos06 WHERE detalle->'equipo'->>'tipo' = 'sensor';` devuelve 1.
