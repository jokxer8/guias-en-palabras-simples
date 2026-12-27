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
