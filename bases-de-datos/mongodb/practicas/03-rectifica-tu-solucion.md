# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-filtra-documentos-y-proyecta-campos.md)

```javascript
db.ranking_lab.find({ paginas: { $gte: 80, $lt: 150 } }, { _id: 0, titulo: 1, paginas: 1 })
db.ranking_lab.find({})
```

Esperamos Rutas de papel (80) e Isla de tinta (120); la segunda consulta devuelve las tres fichas. El límite 150 se excluye por usar $lt.

Resultados esperados; ejecución pendiente.
