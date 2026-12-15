# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md)

## S3 · Marca completa una tarea

Localiza con `SingleOrDefault` después de validar IDs únicos. Al escribir y releer, solo el ID 1 sigue pendiente. Guarda la versión resultante en un archivo de salida separado; para ID 99 no crees salida. No sobrescribas el original.

## S4 · Distingue un archivo vacío de una lista vacía

`[]` es un catálogo válido sin tareas. Cero bytes y `{` no son JSON válido. Un ID duplicado es un error de los datos, aunque el JSON sea correcto. Si se deserializa `null`, recházalo también. No guardes en ninguno de estos casos de error.
