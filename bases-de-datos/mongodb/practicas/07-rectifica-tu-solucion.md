# 07 · Rectifica tu solución

[← Volver al capítulo](../capitulos/07-agrupa-mediante-etapas.md)

Usa una colección nueva y autorizada; si prestamos_07_lab existe, cambia el nombre.

```javascript
db.prestamos_07_lab.insertMany([
  { _id: 711, sala: "Norte", libros: 2, estado: "devuelto" },
  { _id: 712, sala: "Norte", libros: 3, estado: "devuelto" },
  { _id: 713, sala: "Sur", libros: 4, estado: "devuelto" },
  { _id: 714, sala: "Sur", libros: 7, estado: "pendiente" }
])
db.prestamos_07_lab.aggregate([
  { $match: { estado: "devuelto" } },
  { $group: { _id: "$sala", total: { $sum: "$libros" }, registros: { $sum: 1 } } },
  { $sort: { total: 1, _id: 1 } }
])
```

Resultado esperado: Sur (4, 1), Norte (5, 2); el registro 714 no pasa el filtro.


## Rectificación de los tres retos 3.0

Norte suma 5; luego Norte5/2 y Sur2/1. Para empate añade sort por _id después del total; aggregate no cambia documentos con estas etapas.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/07-agrupa-mediante-etapas.md)

## Diagnóstico de la regla y repetición breve

$match elimina pendientes antes de $group; $sum acumula montos o 1 para contar. $sort por total y _id; colección permanece intacta.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
db.ventasF.insertMany([{_id:1,sala:'Norte',monto:2,estado:'pagado'},{_id:2,sala:'Norte',monto:3,estado:'pagado'}])
db.ventasF.aggregate([{$group:{_id:'$sala',total:{$sum:'$monto'}}}])
db.ventasI.insertMany([{_id:1,sala:'Norte',monto:4,estado:'pagado'},{_id:2,sala:'Sur',monto:2,estado:'pagado'},{_id:3,sala:'Norte',monto:1,estado:'pagado'},{_id:4,sala:'Sur',monto:8,estado:'pendiente'}])
db.ventasI.aggregate([{$match:{estado:'pagado'}},{$group:{_id:'$sala',total:{$sum:'$monto'},cantidad:{$sum:1}}},{$sort:{total:-1,_id:1}}])
db.ventasI.insertOne({_id:5,sala:'Sur',monto:3,estado:'pagado'})
db.ventasI.aggregate([{$match:{estado:'pagado'}},{$group:{_id:'$sala',total:{$sum:'$monto'},cantidad:{$sum:1}}},{$sort:{total:-1,_id:1}}])
db.ventasI.find({})
~~~

Fácil Norte5. Intermedia Norte 5/2, Sur 2/1; tras insertar 5, ambos suman5/2 y orden Norte,Sur por _id ascendente. Sin $match, Sur suma13 y cuenta3, un fallo detectable. Consulta completa conserva cinco: aggregate con estas etapas no escribe documentos.
