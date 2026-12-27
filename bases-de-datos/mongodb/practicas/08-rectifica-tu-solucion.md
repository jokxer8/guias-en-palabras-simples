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


## Rectificación de los tres retos 3.0

Los IDs de misma consulta deben coincidir; métricas y plan dependen del motor y datos. Escaneo en colección pequeña no demuestra inutilidad; limita la prueba a laboratorio.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/08-indices-y-planes-de-consulta.md)
