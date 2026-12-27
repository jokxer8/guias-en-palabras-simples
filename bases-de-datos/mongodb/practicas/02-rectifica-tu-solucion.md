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
