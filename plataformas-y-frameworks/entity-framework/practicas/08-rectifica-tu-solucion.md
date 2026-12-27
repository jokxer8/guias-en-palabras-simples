# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-consulta-proyecta-y-distingue-seguimiento.md) · [Pistas](08-pistas.md)

Siembra las tres fichas. En el segundo using usa db.Fichas.Where(f => f.Cantidad >= 3).Select(f => f.Titulo).OrderBy(t => t).ToList(); imprime directamente fila y reporte.Count. Esperamos Mesa, Silla y 2, con cero entidades seguidas. En la consulta normal del último contexto esperamos tres filas y tres entidades seguidas; AsNoTracking devuelve tres filas pero registra cero.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.
