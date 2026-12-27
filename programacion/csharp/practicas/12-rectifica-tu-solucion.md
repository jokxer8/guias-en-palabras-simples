# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md)

## S3 · Marca completa una tarea

Localiza con `SingleOrDefault` después de validar IDs únicos. Al escribir y releer, solo el ID 1 sigue pendiente. Guarda la versión resultante en un archivo de salida separado; para ID 99 no crees salida. No sobrescribas el original.

## S4 · Distingue un archivo vacío de una lista vacía

`[]` es un catálogo válido sin tareas. Cero bytes y `{` no son JSON válido. Un ID duplicado es un error de los datos, aunque el JSON sea correcto. Si se deserializa `null`, recházalo también. No guardes en ninguno de estos casos de error.


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Para IDs 11 y 12 ambos Revisar pendientes, comprueba que encontrar 12 no devuelve 11. El estado de 12 va de false a true; el de 11 permanece false. Una búsqueda por título puede marcar el primero. Variante solicita 11.

### Intermedio

Reutiliza el modelo de lectura y cambio por ID que se describe abajo. La copia de IDs 11,12,13 debe quedar false,true,true; con 999 no hay salida. Cambia solo después de validar y encontrar. Si el archivo fuente cambió, escribiste en su ruta, no en candidato. Variante ID13 ya hecho; documenta que no hay cambio.

### Difícil

La clasificación es []: JSON válido con lista vacía, ningún ID que actualizar; cero bytes y {: JSON inválido; dos IDs 11: JSON válido, datos inválidos. No crees candidato en los cuatro casos. Si una captura genérica devuelve lista vacía, confunde errores con catálogo real; separa el diagnóstico. Variante documento null.

[Regresa al enunciado](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md).
