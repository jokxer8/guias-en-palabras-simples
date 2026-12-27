# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-filtra-documentos-y-proyecta-campos.md)

```javascript
db.ranking_lab.find({ paginas: { $gte: 80, $lt: 150 } }, { _id: 0, titulo: 1, paginas: 1 })
db.ranking_lab.find({})
```

Esperamos Rutas de papel (80) e Isla de tinta (120); la segunda consulta devuelve las tres fichas. El límite 150 se excluye por usar $lt.

Resultados esperados; ejecución pendiente.


## Rectificación de los tres retos 3.0

Primero coinciden 100 y 150. Segundo 50 y 100. En proyección _id:0 y título:1; filtro combinado exige ambos; ningún resultado no significa eliminación. Lista completa conserva cuatro.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/03-filtra-documentos-y-proyecta-campos.md)
