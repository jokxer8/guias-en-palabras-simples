# 05 · Rectifica tu solución

[← Capítulo 05](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Capítulos](../capitulos/README.md)

En la colección desechable verificada, ejecuta por separado:

```javascript
db.puestos_lab.updateOne({ _id: 502 }, { $set: { disponible: false }, $setOnInsert: { sala: "Este" } }, { upsert: true })
db.puestos_lab.updateOne({ _id: 502 }, { $set: { disponible: true }, $setOnInsert: { sala: "Oeste" } }, { upsert: true })
db.puestos_lab.insertOne({ _id: 503, sala: "Centro", disponible: false })
db.puestos_lab.find({})
```

La 502 conserva Este; antes de eliminar revisa que sea tu ficha. Entonces:

```javascript
db.puestos_lab.deleteOne({ _id: 502, sala: "Este", disponible: true })
db.puestos_lab.find({})
```

La 503 sigue presente. Si aparece otra ficha, no es necesario eliminarla. La operación solo apunta a la 502.

**Resultados esperados; ejecución pendiente.**
