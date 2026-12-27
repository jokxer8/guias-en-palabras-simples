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

## Diagnóstico de la regla y repetición breve

$gte incluye límite, $lt lo excluye; combinación de filtro por campos; proyección _id:0 es explícita y no elimina campo de origen.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
db.librosF.insertMany([{_id:1,titulo:'Mapa',paginas:80},{_id:2,titulo:'Guía',paginas:100},{_id:3,titulo:'Atlas',paginas:150}])
db.librosF.find({paginas:{$gte:100}},{_id:0,titulo:1})
db.librosI.insertMany([{_id:1,titulo:'Mapa',paginas:50,disponible:true},{_id:2,titulo:'Guía',paginas:100,disponible:true},{_id:3,titulo:'Atlas',paginas:120,disponible:false}])
db.librosI.find({paginas:{$gte:50,$lt:130},disponible:true},{_id:0,titulo:1})
db.librosI.insertMany([{_id:4,titulo:'Revista',paginas:130,disponible:true}])
db.librosI.find({paginas:{$gte:50,$lt:130},disponible:true},{_id:0,titulo:1})
db.librosI.find({paginas:{$gte:200}})
db.librosI.find({})
~~~

Fácil: Guía y Atlas. Media: Mapa y Guía. Difícil: Revista se excluye por límite superior aunque disponible; Atlas sí está dentro del rango (120), pero su estado no está disponible. >=200 no devuelve fichas; lectura completa sigue teniendo cuatro. Con $lte:130 incluirías Revista indebidamente; si omites disponibilidad, incluirías Atlas (120); si usas $gt:50 perderías Mapa. Comprueba que el filtro excluye ambas causas de forma independiente. No es cuestión de la proyección. Si no se requiere orden, compara conjuntos de títulos.

**Contraprueba 3.2 (27/12/2026):** el [verificador de trazas](verificar_filtros_03.py) extrae las fichas de esta solución y coteja sus campos y los resultados de condiciones correctas e incorrectas en Python, incluida la independencia de disponibilidad y límite superior. No ejecuta MongoDB ni demuestra aprendizaje; el laboratorio del motor permanece pendiente.
