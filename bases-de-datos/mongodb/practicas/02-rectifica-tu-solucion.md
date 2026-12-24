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
