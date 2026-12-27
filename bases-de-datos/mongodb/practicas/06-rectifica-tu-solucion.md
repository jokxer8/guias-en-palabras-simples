# 06 · Rectifica tu solución

[← Capítulo 06](../capitulos/06-modela-colecciones-e-inspecciona-metadatos.md) · [Capítulos](../capitulos/README.md)

En las mismas colecciones de laboratorio, si las fichas 611 y 612 son las originales y 613 no existe:

```javascript
db.libros_modelo_lab.insertOne({ _id: 613, titulo: "Mar", autor_id: 601, ubicacion: { sala: "Norte", nivel: 3 } })
db.libros_modelo_lab.find({ "ubicacion.sala": "Norte" })
db.getCollectionInfos({ name: "autores_lab" }, { nameOnly: true })
```

Antes había una ficha de Norte; ahora hay dos (611 y 613). El último comando devuelve la descripción de autores_lab, no su contenido.

**Resultados esperados; ejecución pendiente.**


## Rectificación de los tres retos 3.0

Referencia solo guarda valor; consulta de sala selecciona correctos; identifica autor ausente sin borrar documento. getCollectionInfos describe la colección, no comprueba contenidos.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/06-modela-colecciones-e-inspecciona-metadatos.md)
