# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1 · Inventario de archivos de una biblioteca
**Resolución razonada:** a=0, b=2, c=6; dentro del límite a y b, dos filas. Select-Object limita vista, no cambia ficheros. Usa Sort-Object Name, Where-Object con -le y Export-Csv a destino nuevo, Import-Csv reimporta texto; al comparar Length convierte a número.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 2 · Informe de preparación de actividades
**Resolución razonada:** 3×4=12 y 5×0=0 son válidos; cantidad 0 se rechaza. JSON tiene false lógico, plazas 3 numéricas. Ruta ausente genera error separable con Stop/catch. Trabajo devuelve 3 después de Receive-Job; estado previo variable. Get-Command consulta disponibilidad, WhatIf no renombra. Retira solo el trabajo propio.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 3 · Verificación de respaldos ficticios
**Resolución razonada:** Al inicio el grupo de coincidencias tiene dos miembros; tras cambiar la copia no se mantienen en el mismo grupo si el nuevo contenido es distinto de todos. WhatIf no crea CSV, caso normal produce tres filas, destino existente falla sin reemplazar. Compara contenido antes/después y protege fuente. La ausencia de Pester deja prueba automatizada pendiente.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.
