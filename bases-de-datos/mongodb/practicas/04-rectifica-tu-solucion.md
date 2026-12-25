# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-actualiza-documentos-con-operadores.md)

```javascript
db.prestamos_lab.updateOne({ _id: 402 }, { $set: { revisado: true } })
db.prestamos_lab.updateOne({ _id: 402 }, { $set: { revisado: true } })
db.prestamos_lab.find({})
```

Esperamos 1/1 y luego 1/0 en coincidencias/modificaciones. Ambas fichas quedan con una copia. La segunda asignación ya tenía el valor indicado, no suma ni resta.

Resultados esperados; ejecución pendiente.
