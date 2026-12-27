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
