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

## Diagnóstico de la regla y repetición breve

Referencia no es unión validada automáticamente; buscar autor por ID permite comprobar; getCollectionInfos describe colección no integridad referencial.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
db.autores.insertOne({_id:'A1',nombre:'Ada'})
db.libros.insertOne({_id:'L1',titulo:'Mapa',sala:'Norte',autor_id:'A1'})
db.libros.insertOne({_id:'L2',titulo:'Atlas',sala:'Sur',autor_id:'A1'})
db.libros.find({sala:'Sur'})
db.libros.insertOne({_id:'L3',titulo:'Guía',sala:'Norte',autor_id:'A99'})
db.libros.find({_id:'L3'})
db.autores.find({_id:'A99'})
db.getCollectionInfos({name:'libros'})
db.libros.find({})
~~~

Modelo: A1 es identificador de autor, L1/L2 son distintos libros. Consulta Sur devuelve L2; L3 existe pero A99 no, eso es inconsistencia semántica del modelo, no rechazo automático de MongoDB. getCollectionInfos documenta colección, no valida autores. Consulta final conserva tres libros; no borres L3 para ocultar el problema. En una solución de papel, basta representar documentos y búsquedas con su evidencia esperada.
