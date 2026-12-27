# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1 · Colección de material de arte
**Resolución razonada:** Primera consulta devuelve 11 y 12 (Papel/Pincel), 13 excluida por ambos criterios y 14 por stock. Proyecta con _id:0. $inc:-1 sobre ID 11 deja 3, sigue en filtro; los otros tres intactos. matchedCount y modifiedCount esperados 1; total 4.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 2 · Informe de reservas de salas
**Resolución razonada:** El nuevo ID se inserta primero, después coincide y cambia cupo a 2, sin cambiar sala. Norte 6/2, Sur 5/2; pendiente no cuenta. Metadatos describen colección, no prueban relación. Comparar mismas filas antes/después de índice; métricas dependen de motor. Borrar nueva deja Sur 3/1, original intacto, total 4.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.
