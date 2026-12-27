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

## Diagnóstico de la regla y repetición breve

createIndex modifica metadato autorizado solo en copia; explain muestra plan y métricas dependientes de motor, índices no garantizan uso.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
db.fichasPlan.insertMany([{_id:1,categoria:'papel',sala:'Norte'},{_id:2,categoria:'tinta',sala:'Sur'},{_id:3,categoria:'papel',sala:'Sur'},{_id:4,categoria:'cartón',sala:'Norte'}])
db.fichasPlan.find({categoria:'papel'})
db.fichasPlan.find({categoria:'papel'}).explain('executionStats')
db.fichasPlan.createIndex({categoria:1})
db.fichasPlan.find({categoria:'papel'})
db.fichasPlan.find({categoria:'papel'}).explain('executionStats')
db.fichasPlanD.insertMany([{_id:1,categoria:'papel',sala:'Norte'},{_id:2,categoria:'tinta',sala:'Sur'},{_id:3,categoria:'papel',sala:'Sur'},{_id:4,categoria:'cartón',sala:'Norte'}])
db.fichasPlanD.createIndex({categoria:1})
db.fichasPlanD.find({categoria:'papel'}).explain('executionStats')
db.fichasPlanD.find({sala:'Norte'}).explain('executionStats')
~~~

Fácil/media IDs1 y3 antes/después; difícil filtro Norte IDs1 y4, ambos retornan dos. Examina totalKeysExamined, totalDocsExamined y nReturned reales; no se puede fijar SCAN o IXSCAN ni un coste menor sin ejecutar. Si reportas menos tiempo solo por crear índice, no demostraste rendimiento. Modelo en papel no es medición.
