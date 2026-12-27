# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md)

## S3 · Marca completa una tarea

Localiza con `SingleOrDefault` después de validar IDs únicos. Al escribir y releer, solo el ID 1 sigue pendiente. Guarda la versión resultante en un archivo de salida separado; para ID 99 no crees salida. No sobrescribas el original.

## S4 · Distingue un archivo vacío de una lista vacía

`[]` es un catálogo válido sin tareas. Cero bytes y `{` no son JSON válido. Un ID duplicado es un error de los datos, aunque el JSON sea correcto. Si se deserializa `null`, recházalo también. No guardes en ninguno de estos casos de error.


## Rectificación de los tres retos 3.0

Solo cambia ID 12. ID 999 no produce escritura. [] es lista válida, vacío y { no son JSON válido, IDs repetidos pueden ser JSON válido pero violan la regla; no los confundas.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md)
