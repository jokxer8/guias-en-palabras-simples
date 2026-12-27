# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas iniciales corresponden al caso original; consulta abajo las ampliaciones 3.1. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1 · Inventario de archivos de una biblioteca
**Resolución del caso original:** a=0, b=2, c=6; dentro del límite a y b, dos filas. Select-Object limita vista, no cambia ficheros. Usa Sort-Object Name, Where-Object con -le y Export-Csv a destino nuevo, Import-Csv reimporta texto; al comparar Length convierte a número.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 2 · Informe de preparación de actividades
**Resolución del caso original:** 3×4=12 y 5×0=0 son válidos; cantidad 0 se rechaza. JSON tiene false lógico, plazas 3 numéricas. Ruta ausente genera error separable con Stop/catch. Trabajo devuelve 3 después de Receive-Job; estado previo variable. Get-Command consulta disponibilidad, WhatIf no renombra. Retira solo el trabajo propio.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 3 · Verificación de respaldos ficticios
**Resolución del caso original:** Al inicio el grupo de coincidencias tiene dos miembros; tras cambiar la copia no se mantienen en el mismo grupo si el nuevo contenido es distinto de todos. WhatIf no crea CSV, caso normal produce tres filas, destino existente falla sin reemplazar. Compara contenido antes/después y protege fuente. La ausencia de Pester deja prueba automatizada pendiente.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.


## Comprobaciones discriminantes y recuperación 3.1

<a id="modulo-1"></a>

<details>
<summary>Módulo 1 · Comprueba la competencia concreta</summary>

a=0,b=2,c=6,d=3: seleccionados a,b,d (3), total 4; directorio no entra. Detecta -lt por d ausente, no usar -File por directorio, y contabilizar CSV propio. Código 007 sigue string.

[Regresa al enunciado](EVALUACIONES.md#modulo-1).

</details>

<a id="recuperacion-1"></a>

<details>
<summary>Módulo 1 · Rectificación de recuperación</summary>

7 días: a,b seleccionados dos, total tres, 003 texto. 30 días: vacío y 5 seleccionados (2), origen tres archivos, CSV externo, comparación entera.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-1).

</details>

<a id="modulo-2"></a>

<details>
<summary>Módulo 2 · Comprueba la competencia concreta</summary>

Cálculos 12/0/rechazo; primer JSON false Boolean, segundo false String, inválido produce error. Trabajos 3 y 0 pueden terminar correctamente. Cmdlet reconocido no equivale a ejecutado; inventado ausente. WhatIf conserva nombre. Detecta omitir validación o confundir salida vacía con éxito.

[Regresa al enunciado](EVALUACIONES.md#modulo-2).

</details>

<a id="recuperacion-2"></a>

<details>
<summary>Módulo 2 · Rectificación de recuperación</summary>

7 días: 9/rechazo, false lógico, trabajo 2, nombre intacto. 30 días: cantidad cero rechazar; precio cero permitido, String false distinto de Boolean; error ausente y trabajo cero correcto separados.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-2).

</details>

<a id="modulo-3"></a>

<details>
<summary>Módulo 3 · Comprueba la competencia concreta</summary>

Grupo a/b al principio; después ninguna coincidencia, total 3 y tamaños iguales 2. Demuestra que tamaño no detecta duplicidad. CSV tres filas de datos con Extension .txt; subcarpeta excluida. WhatIf no crea, destino ocupado conserva centinela, normal fichero nuevo. Ningún original se elimina.

[Regresa al enunciado](EVALUACIONES.md#modulo-3).

</details>

<a id="recuperacion-3"></a>

<details>
<summary>Módulo 3 · Rectificación de recuperación</summary>

7 días: grupo A/B, otros únicos, cuatro archivos, WhatIf sin escritura. 30 días: a/c coinciden inicialmente, después ninguno; tres tamaños iguales y tres archivos; centinela no cambia.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-3).

</details>
