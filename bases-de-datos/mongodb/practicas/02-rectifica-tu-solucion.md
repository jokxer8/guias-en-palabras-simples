# Rectifica tu solución · Inserta y consulta documentos

[Volver al capítulo](../capitulos/02-inserta-y-consulta-documentos.md) · [Pistas](02-pistas.md)

Ejemplo: si 201 y 203 están prestados, la consulta esperada los incluye solo a ellos. Para una colección nueva de práctica, un modelo posible es:

```javascript
db.materiales.insertMany([
  { _id: 201, nombre: "Pizarra", prestado: true },
  { _id: 202, nombre: "Regla", prestado: false },
  { _id: 203, nombre: "Transportador", prestado: true }
])
db.materiales.find({})
db.materiales.find({ prestado: true })
```

Deben aparecer tres fichas y después 201 y 203, sin ordenar. Si no coinciden, revisa tipos y base seleccionada.


## Rectificación de los tres retos 3.0

Los dos IDs son únicos. Solo aulas con true booleano coinciden; texto "true" no equivale. ID duplicado provoca error; revisa los documentos existentes después.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/02-inserta-y-consulta-documentos.md)

## Diagnóstico de la regla y repetición breve

_id único y boolean true no equivale cadena 'true'; find({}) lee todos, filtro exacto distingue tipos.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
db.fichas.insertMany([{_id:1,nombre:'Mapa',disponible:true},{_id:2,nombre:'Regla',disponible:false}])
db.fichas.find({})
db.salas.insertMany([{_id:1,nombre:'Norte',abierta:true},{_id:2,nombre:'Sur',abierta:false},{_id:3,nombre:'Este',abierta:true}])
db.salas.find({abierta:true})
db.salas.find({}) // Cuenta las tres fichas observadas
db.fichas.insertMany([{_id:3,nombre:'Atlas',disponible:'true'}])
db.fichas.find({disponible:true})
db.fichas.find({disponible:'true'})
db.fichas.insertMany([{_id:1,nombre:'Otro',disponible:false}])
db.fichas.find({})
~~~

Fácil: IDs1/2. Intermedia: 1 y3 abiertas de tres. Difícil: booleano true selecciona ID1; cadena true selecciona ID3. La penúltima orden es un fallo intencional (ID repetido); antes de ejecutarla confirma la colección desechable. El motor debe rechazarla y la última lectura conserva Mapa, Regla y Atlas. Si el error se ignora sin cotejar valores, no se demuestra integridad.
