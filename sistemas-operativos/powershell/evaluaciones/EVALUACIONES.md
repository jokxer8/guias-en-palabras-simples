# Evaluaciones acumulativas · En palabras simples 3.1

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Parte de los datos ficticios indicados; utiliza las variaciones propuestas y anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–05 | [Módulo 1](#módulo-1) · Inventario de archivos de una biblioteca |
| 06–11 | [Módulo 2](#módulo-2) · Informe de preparación de actividades |
| 12–14 | [Módulo 3](#módulo-3) · Verificación de respaldos ficticios |

<a id="modulo-1"></a>

## Módulo 1
**Capítulos 01–05 · Inventario de archivos de una biblioteca**

En una carpeta de laboratorio copia [los datos preparados](../practicas/datos/modulo-01/README.md): a.txt vacío, b.txt con 2 bytes, c.txt con 6 y largo.txt con 12 bytes (ASCII, sin salto). Conserva limite.txt para después. Guarda variable texto de estante "007" y el límite entero 3. Lista propiedades Name/Length, ordena por nombre y exporta el **inventario completo** a CSV fuera de la carpeta.

Reimporta el inventario completo. Comprueba cuántas filas tiene, sus nombres, Length y tipo; utiliza GetType().Name del capítulo 02. Después clasifica el tamaño no mayor a 3 dos veces: primero compara las cantidades de la reimportación directamente como texto con "3"; luego usa conversión a entero con los datos seguros del CSV preparado. Antes de comparar, predice ambas listas y explica si una coincide por azar con la regla del negocio. No conviertas el código de estante.

Como evidencia de conservación, registra nombre, Length y contenido literal de cada archivo ASCII antes y después (puedes abrirlos con un editor de texto sin guardar, sin añadir saltos; el cotejo es auxiliar y no exige comandos nuevos).

**Criterios de aceptación:** Entrega versión y edición, captura o transcripción de tabla, CSV reimportado y explicación. Los cuatro archivos deben seguir intactos (nombre, contenido y tamaño), el código 007 conservar tipo String y ceros, Length debe distinguir texto reimportado y entero convertido, ambas listas y recuentos deben quedar registrados y el CSV no debe entrar en su propio inventario.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Recorrido:** [cierre del módulo](../capitulos/05-filtra-objetos-y-exporta-csv.md) · [refuerzo desde capítulo 01](../capitulos/01-reconoce-la-consola-y-sus-objetos.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](RECTIFICA-EVALUACIONES.md#modulo-1). Continúa con [capítulo 06](../capitulos/06-reutiliza-un-calculo-con-un-modulo.md) cuando puedas resolverlo sin instrucciones completas.

**Segunda prueba discriminante (después del caso original):** Añade el archivo preparado limite.txt (3 bytes) y un subdirectorio vacío llamado carpeta. No cambies los originales. El inventario debe restringirse a archivos. Exporta a un CSV de destino nuevo, reimporta y convierte Length a entero para comparar; registra los cinco nombres (incluido el límite), tipos, las filas seleccionadas, su conteo y contenido conservado. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-1"></a>

### Recuperación del módulo 1

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Nombres A=0 y B=12 bytes con límite 3, estante "007". Explica qué tipo tiene Length tras importar CSV y qué conversión necesitas para decidir.

- **7 días:** Nueva carpeta a=1,b=3,c=4 bytes ASCII, estante "003"; exporta al límite 3 fuera de origen, recuenta y comprueba tipos.
- **30 días:** Carpeta con archivo vacío, archivo 5 bytes, otro 10, límite 5 y subcarpeta. Un informe omite vacío y cuenta CSV de salida; diagnostica y prepara prueba que lo detecte.

[Rectifica luego de intentar las actividades](RECTIFICA-EVALUACIONES.md#recuperacion-1).

<a id="modulo-2"></a>

## Módulo 2
**Capítulos 06–11 · Informe de preparación de actividades**

Crea un módulo de laboratorio para calcular cantidad × precio (cantidad positiva), trabaja con 3×4, 5×0 y 0×9. Crea archivo JSON separado {"sala":"Aula","disponible":false,"plazas":3}; interpreta propiedades, prueba lectura de archivo ausente, crea trabajo en segundo plano que cuente tres fichas y comprueba disponibilidad de un comando conocido. Previsualiza renombrar un archivo ficticio con WhatIf.

**Criterios de aceptación:** Entrega cálculo/validación, estado y detalle del error, resultado del trabajo y versión; no edites perfiles, políticas ni credenciales. Nunca ejecutes renombrado real; no confundas nombre disponible con ejecución confirmada.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Recorrido:** [cierre del módulo](../capitulos/11-comprueba-version-y-comandos-disponibles.md) · [refuerzo desde capítulo 06](../capitulos/06-reutiliza-un-calculo-con-un-modulo.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](RECTIFICA-EVALUACIONES.md#modulo-2). Continúa con [capítulo 12](../capitulos/12-practica-facil-inventaria-archivos.md) cuando puedas resolverlo sin instrucciones completas.

**Segunda prueba discriminante (después del caso original):** Añade JSON {"disponible":"false","plazas":3} y texto inválido {"disponible":false "plazas":3}. Cuenta en trabajo propio también lista vacía. Comprueba nombre Get-Command y uno ficticio Get-InformeInexistente2027. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-2"></a>

### Recuperación del módulo 2

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Compara cálculo 3×0 con 0×3 y JSON {"abierta":"false"}; explica por qué cero o texto no bastan para declarar un resultado correcto.

- **7 días:** Función 1×9 y 0×9, JSON {"aula":"B","abierta":false}, trabajo cuenta dos fichas; simula renombrar nota a libro.
- **30 días:** Función devuelve 0 tanto para cantidad 0 precio 3 como cantidad 3 precio 0: distingue caso inválido de válido. JSON booleano como texto, ruta ausente y trabajo cero; registra estados sin inferir caída externa.

[Rectifica luego de intentar las actividades](RECTIFICA-EVALUACIONES.md#recuperacion-2).

<a id="modulo-3"></a>

## Módulo 3
**Capítulos 12–14 · Verificación de respaldos ficticios**

En carpeta nueva crea tres archivos: original y copia exactamente iguales, otro con contenido distinto. Obtén inventario y grupos de huellas; a partir del comando de inventario crea una variante CSV con Name, Length y Extension, en destino fuera del origen. Registra previsualización, ejecución y destino existente en carpetas separadas.

**Criterios de aceptación:** La agrupación no debe borrar ningún archivo. Modifica una sola copia ficticia para demostrar que deja de pertenecer al mismo grupo. Conserva archivos, resultados, versión y tabla de pruebas; Pester solo si disponible.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)


**Recorrido:** [cierre del módulo](../capitulos/14-practica-avanzada-comando-de-revision-auditable.md) · [refuerzo desde capítulo 12](../capitulos/12-practica-facil-inventaria-archivos.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](RECTIFICA-EVALUACIONES.md#modulo-3). Regresa a la portada y revisa los requisitos del próximo tramo previsto en el Plan Maestro.

**Criterios discriminantes y datos completos:** Crea exactamente a.txt=AA, b.txt=AA, c.txt=AB, luego cambia b a AC (ASCII sin salto). Añade subcarpeta vacía. Para destino previamente ocupado crea centinela "NO CAMBIAR" en carpeta externa; compara antes/después. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Dos archivos iguales por tamaño; uno contiene A y otro B. Explica cómo contrastar huellas y qué confirma WhatIf.

- **7 días:** Carpeta con A.txt="A", B.txt="A", C.log="B", vacío.txt vacío. Agrupa huellas, exporta tres columnas y prueba WhatIf fuera de fuente.
- **30 días:** Una copia de respaldo tiene a.txt AB, b.txt AC, c.txt AB; luego c.txt cambia a AD. Diseña comprobaciones de tamaño/huella y destino ocupado; conserva todo.

[Rectifica luego de intentar las actividades](RECTIFICA-EVALUACIONES.md#recuperacion-3).


## Cómo valorar el resultado

La escala local antigua de cuatro criterios (0–2, total 8) puede servir como diagnóstico orientativo, no como calificación de competencia. Aplica la rúbrica general de 100 puntos por separado. En cada práctica registra autonomía 0–4: 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta.

[Guía de rúbricas](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Metodología](../../../docs/educacion/METODOLOGIA-EDUCATIVA.md)


**Evaluación acumulativa:** [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) con criterios esenciales de funcionamiento, protección de datos y seguridad; 80/100 orientativo, no se aprueba sin cumplirlos. Registra grado de ayuda 0–4 aparte y repite caso equivalente si falta dominio.
