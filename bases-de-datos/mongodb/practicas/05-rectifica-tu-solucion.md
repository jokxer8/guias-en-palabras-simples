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

## Diagnóstico de la regla y repetición breve

upsert crea cuando no coincide; $setOnInsert solo al insertar, $set actualiza. deleteOne filtro exacto y deletedCount 0/1.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
db.fichas51.updateOne({_id:51},{$set:{estado:'pendiente'},$setOnInsert:{sala:'Norte'}},{upsert:true})
db.fichas51.find({_id:51})
db.fichas51.updateOne({_id:51},{$set:{estado:'confirmado'},$setOnInsert:{sala:'Sur'}},{upsert:true})
db.fichas51.find({_id:51})
db.fichasDel.insertMany([{_id:52,sala:'Norte',estado:'pendiente'},{_id:53,sala:'Sur',estado:'confirmado'}])
db.fichasDel.find({})
db.fichasDel.deleteOne({_id:52})
db.fichasDel.find({_id:53})
db.fichasDel.deleteOne({_id:99})
db.fichasDel.find({})
~~~

En fácil se inserta ID51 Norte/pendiente; media: Norte/confirmado, sala no cambia a Sur porque $setOnInsert solo se aplica al insertar. Difícil: deletedCount esperado 1 para 52 y 0 para99; el único documento restante es 53. Si cambias sala en $set, el segundo caso incumple; si borras 53, la comprobación detecta pérdida. Nunca repitas el ejemplo sobre colecciones reales.
