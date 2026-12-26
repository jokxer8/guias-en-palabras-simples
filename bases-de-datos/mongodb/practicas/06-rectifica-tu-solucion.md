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
