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
