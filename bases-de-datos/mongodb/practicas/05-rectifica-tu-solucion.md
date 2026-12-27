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


## Rectificación de los tres retos 3.0

Primera operación inserta; al repetir $setOnInsert no cambia sala original; estado sí puede cambiar. deleteOne sobre 52 devuelve eliminación de una, 53 permanece; 99 no borra.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md)
