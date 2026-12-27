# 08 · Rectifica tu solución

[← Volver al capítulo](../capitulos/08-indices-y-planes-de-consulta.md)

En base desechable, verifica que repuestos_08_lab no exista y usa otro nombre si existe.

```javascript
db.repuestos_08_lab.insertMany([
  { _id: 811, categoria: "cable" },
  { _id: 812, categoria: "adaptador" },
  { _id: 813, categoria: "cable" },
  { _id: 814, categoria: "funda" }
])
db.repuestos_08_lab.find({ categoria: "cable" })
db.repuestos_08_lab.find({ categoria: "cable" }).explain("executionStats")
db.repuestos_08_lab.createIndex({ categoria: 1 })
db.repuestos_08_lab.getIndexes()
db.repuestos_08_lab.find({ categoria: "cable" })
db.repuestos_08_lab.find({ categoria: "cable" }).explain("executionStats")
```

IDs esperados: 811, 813; nReturned 2. Registra las métricas reales, no las deduzcas del nombre del índice.
