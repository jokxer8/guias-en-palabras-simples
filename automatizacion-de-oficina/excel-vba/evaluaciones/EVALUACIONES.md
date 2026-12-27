# Evaluaciones acumulativas · En palabras simples 3.1

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Parte de los datos ficticios indicados; utiliza las variaciones propuestas y anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–04 | [Módulo 1](#módulo-1) · Etiquetas de una biblioteca |
| 05–08 | [Módulo 2](#módulo-2) · Revisión de solicitudes de taller |

<a id="modulo-1"></a>

## Módulo 1
**Capítulos 01–04 · Etiquetas de una biblioteca**

En libro de práctica .xlsm con hoja Etiquetas, A1=4 y A2=7, crea Sub con saludo, lee ambos valores usando referencias explícitas y muestra suma. Declara String para texto «Libro 15» y Long para longitud usando Len. Crea arreglo de cantidades (4,1,7) con mínimo 4; solicita revisar posiciones 1,2,3,0 en ejecuciones separadas.

**Criterios de aceptación:** Entrega libro ficticio y tabla de predicciones/observaciones. El código no debe escribir celdas; comprueba caso límite 4, posición inválida 0 y longitud de etiqueta con espacio. No habilites macros de procedencia desconocida.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Recorrido:** [cierre del módulo](../capitulos/04-decisiones-y-arreglos.md) · [refuerzo desde capítulo 01](../capitulos/01-crea-una-macro-de-practica-segura.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](RECTIFICA-EVALUACIONES.md#modulo-1). Continúa con [capítulo 05](../capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md) cuando puedas resolverlo sin instrucciones completas.

**Segunda prueba discriminante (después del caso original):** Usa un arreglo declarado (1 To 3), no un Array de base supuesta. Añade posición 4 además de 0. Conserva A1/A2 y compara longitud también con "Libro15" sin espacio. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-1"></a>

### Recuperación del módulo 1

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Explica qué conservan String y Long con código "007" y cantidad 7; señala cómo comprobar posición 4 cuando el arreglo tiene 3 posiciones.

- **7 días:** En hoja Etiquetas de copia nueva A1=3, A2=9, etiqueta "A 7"; calcula suma/longitud y clasifica arreglo 3,4,0 con mínimo 3; prueba posición 0 y 3.
- **30 días:** Un colega entrega etiqueta "Caja 4", celdas 5 y 6 y arreglo 1,5,8 con mínimo 5. Diagnostica por qué el segundo valor sale insuficiente, prueba posición 4 y conserva celdas.

[Rectifica luego de intentar las actividades](RECTIFICA-EVALUACIONES.md#recuperacion-1).

<a id="modulo-2"></a>

## Módulo 2
**Capítulos 05–08 · Revisión de solicitudes de taller**

En hoja propia Gestion crea tabla Taller con columnas Código/Estado/Cupos y cinco filas: T1/Pendiente/2, T2/Hecho/1, T1/Pendiente/4, T3/Pendiente/3, vacío/Hecho/1. En hoja aparte prepara registro con encabezado A1, códigos A2 y A4 y hueco A3. Cuenta filas no vacías sin asumir continuidad; usa ThisWorkbook y Worksheet correctos. Filtra Pendiente en Taller, configura validación de enteros de 1 a 5 en Cupos y detecta todos los IDs repetidos escribiendo señales en columna libre.

**Criterios de aceptación:** Entrega dos hojas con macro propia, tabla de evidencia con recuento, visibilidad, prueba manual 0/5, duplicados y filas tras retirar filtro. No borres datos ni reuses validaciones previas; no confundas código vacío con duplicado.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)


**Recorrido:** [cierre del módulo](../capitulos/08-detecta-duplicados-sin-eliminar.md) · [refuerzo desde capítulo 05](../capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](RECTIFICA-EVALUACIONES.md#modulo-2). Regresa a la portada y revisa los requisitos del próximo tramo previsto en el Plan Maestro.

**Segunda prueba discriminante (después del caso original):** Añade T1 minúsculo como t1/Pendiente/5 al final y cambia código único T3 a T4. Prueba manualmente 0, 5 y 6 en una copia. Las filas se cuentan tras limpiar el filtro. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-2"></a>

### Recuperación del módulo 2

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Dibuja hoja auxiliar con A2=X, A6=Y, huecos. Explica última fila y número de datos, y por qué seleccionar libro explícito evita leer otra copia.

- **7 días:** Nueva tabla R1/Pendiente/1, R2/Hecho/4, r1/Pendiente/5, vacío/Pendiente/2. Hoja auxiliar códigos en A2 y A5. Registra recuento y marcas; prueba 0/1/5/6.
- **30 días:** Un filtro deja dos filas visibles de cinco, códigos A,B,B,C,vacío; hoja auxiliar tiene códigos en A2/A6. Elige comprobaciones que distingan ocultar de borrar, duplicados y fila final; documenta sin escribir en origen.

[Rectifica luego de intentar las actividades](RECTIFICA-EVALUACIONES.md#recuperacion-2).


## Cómo valorar el resultado

La escala local antigua de cuatro criterios (0–2, total 8) puede servir como diagnóstico orientativo, no como calificación de competencia. Aplica la rúbrica general de 100 puntos por separado. En cada práctica registra autonomía 0–4: 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta.

[Guía de rúbricas](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Metodología](../../../docs/educacion/METODOLOGIA-EDUCATIVA.md)


**Evaluación acumulativa:** [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) con criterios esenciales de funcionamiento, protección de datos y seguridad; 80/100 orientativo, no se aprueba sin cumplirlos. Registra grado de ayuda 0–4 aparte y repite caso equivalente si falta dominio.
