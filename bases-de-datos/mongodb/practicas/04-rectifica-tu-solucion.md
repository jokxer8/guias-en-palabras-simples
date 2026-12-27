# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-actualiza-documentos-con-operadores.md)

```javascript
db.prestamos_lab.updateOne({ _id: 402 }, { $set: { revisado: true } })
db.prestamos_lab.updateOne({ _id: 402 }, { $set: { revisado: true } })
db.prestamos_lab.find({})
```

Esperamos 1/1 y luego 1/0 en coincidencias/modificaciones. Ambas fichas quedan con una copia. La segunda asignación ya tenía el valor indicado, no suma ni resta.

Resultados esperados; ejecución pendiente.


## Rectificación de los tres retos 3.0

4 queda 1. Primera asignación cambia una, repetir puede tener una coincidencia y cero cambios; 99 no coincide, ficha 7 no cambia. $inc se aplica solo al documento filtrado.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/04-actualiza-documentos-con-operadores.md)

## Diagnóstico de la regla y repetición breve

$inc cambia según delta, $set asigna valor exacto. Repetir $set puede coincidir sin modificar; filtro inexistente da cero coincidencias.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
db.fichasF.insertMany([{_id:4,copias:2}])
db.fichasF.updateOne({_id:4},{$inc:{copias:-1}})
db.fichasF.find({_id:4})
db.fichasI.insertMany([{_id:5,estado:'pendiente'}])
db.fichasI.updateOne({_id:5},{$set:{estado:'revisada'}})
db.fichasI.updateOne({_id:5},{$set:{estado:'revisada'}})
db.fichasD.insertMany([{_id:6,cantidad:2},{_id:7,cantidad:4}])
db.fichasD.updateOne({_id:6},{$inc:{cantidad:2}})
db.fichasD.updateOne({_id:99},{$inc:{cantidad:2}})
db.fichasD.find({})
~~~

ID4 queda 1; ID5 primero coincide y modifica 1, la segunda coincide 1 y modifica 0. En difícil ID6 queda 4 y ID7 permanece 4, ID99 no coincide. No confundir 0 cambios con error necesariamente; revisa los contadores y lectura. Un filtro vacío no sustituye ID exacto.
