# Evaluaciones acumulativas · En palabras simples 3.1

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Parte de los datos ficticios indicados; utiliza las variaciones propuestas y anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–04 | [Módulo 1](#módulo-1) · Etiquetas de una biblioteca |
| 05–08 | [Módulo 2](#módulo-2) · Revisión de solicitudes de taller |
| 09–12 | [Módulo 3](#modulo-3) · Entrega de feria |
| 13–14 | [Módulo 4](#modulo-4) · Entrega de inventario |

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

<a id="modulo-3"></a>

## Módulo 3

[Regresar al capítulo 12](../capitulos/12-archivos-y-propiedades.md) · [Refuerzo desde 09](../capitulos/09-formato-condicional-y-rangos-combinados.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación](RECTIFICA-EVALUACIONES.md#modulo-3) · [Continuación: capítulo 13](../capitulos/13-automatizacion-entre-aplicaciones-y-binding.md).

**Entrega de feria · capítulos 09–12.** Libro propio local Feria.xlsm, hojas Datos y Resumen. En Datos A1:B6: Categoría/Importe, Azur/0, Verde/2, Azur/5, Verde/6, Azur/2. Resalta importes >=2 sin tocar los valores. Crea Function Tarifa(cantidad) que devuelve cantidad*4, con InputBox numérico en Sub, permite 0..5 inclusive y separa Cancelar; prueba 0,2,5,6,Cancelar. Crea tabla dinámica por categoría con Suma, gráfico de columnas y total, compara con SumIf; cambia Azur de última fila a 7 en copia, actualiza. Junto al libro prepara evidencia.txt de texto ASCII LISTO sin salto (5 bytes), cero.txt vacío y no crees falta.txt. Informa identidad y estado/tamaño de los tres con ruta explícita.
**Criterios esenciales:** no borrar ni modificar origen salvo la copia indicada; formato incluye límites y no altera valores; cancelar no es cero; suma no es recuento; ausencia no es cero bytes; libro explícito. Entrega predicciones, código propio, tabla de estados y evidencia. No habilites macros ajenas; si no tienes Excel, traza conceptual y ejecución pendiente.

Aplica rúbrica común: 80/100 orientativo más todos los criterios esenciales. Registra autonomía 0–4, entorno, predicción y observación separada. Si necesitas ayuda, comienza por la sección pertinente del capítulo y registra el apoyo. Consulta rectificación después del intento y repite con datos nuevos.

### Ayuda del módulo 3 (solo tras intentar)

<details>
<summary>Pista 1</summary>

Qué cambios son visuales y cuáles corresponden a los datos de la copia?

</details>

<details>
<summary>Pista 2</summary>

Qué valores distinguen el límite y la cancelación?

</details>

<details>
<summary>Pista 3</summary>

Contrasta SumIf con tabla dinámica y estado de archivos, antes y después.

</details>

<details>
<summary>Pista 4</summary>

Organiza una tabla con origen, operación, suma, recuento y estado de existencia; verifica que Dir(ruta) ...

</details>

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

Cuenta los intervalos desde que completes el módulo y su evaluación acumulativa.

- 24 h: importes 0,2,3 con formato >=2; prueba entrada 0 y Cancelar.
- 7 días: tabla S/0,T/5,S/4,T/5; suma por categoría, cambia último 5 a 7; archivo s.txt de 1 byte y t.txt ausente.
- 30 días: reporte con R/3,R/2,S/5 y una nueva R/4 fuera del rango; archivo vacío propio y otro ausente. Diagnostica falta de actualización y preserva distinción de archivo.

[Rectifica después](RECTIFICA-EVALUACIONES.md#recuperacion-3).

<a id="modulo-4"></a>

## Módulo 4

[Regresar al capítulo 14](../capitulos/14-sql-local-depuracion-y-seguridad.md) · [Refuerzo desde 13](../capitulos/13-automatizacion-entre-aplicaciones-y-binding.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación](RECTIFICA-EVALUACIONES.md#modulo-4) · [Continuación: prácticas finales, Plan Maestro](../PLAN-MAESTRO.md).

**Entrega de inventario · capítulos 13–14.** En carpeta ficticia, base con filas Libro/0, Libro/6, Taza/2, D'Ana/1. Diseña consulta de lectura parametrizada para Libro, D'Ana y Nada. Traza resultados y diferencia error de apertura. Prepara nota temporal en instancia propia de Word con texto «Libro: 2 coincidencias». Decide enlace temprano o tardío y justifica qué dependencia exige. Simula fallo al crear documento y conserva una sesión ajena sin tocarla. Entrega código propio o trazas separadas de consulta y nota, predicción, comparación y explicación.

**Criterios esenciales:** cero no es ausencia; dos filas Libro; apóstrofo como dato; error no equivale a cero filas; sin escritura de origen ni cierre de sesión ajena. Aplica rúbrica común: 80/100 orientativo más criterios esenciales. Registra autonomía 0–4, entorno, predicción y observación; ejecución pendiente sin Office y proveedor ACE. Reintenta tras corregir.

### Ayuda del módulo 4 (solo tras intentar)

<details>
<summary>Pista 1</summary>

Separa consulta y documento; cuál recurso creó tu macro y cuál ya existía?

</details>

<details>
<summary>Pista 2</summary>

Cuenta coincidencias y saldos por separado. Qué ocurre con el apóstrofo?

</details>

<details>
<summary>Pista 3</summary>

Usa SQL fijo con marcador ?; protege cada referencia que podría no existir al limpiar.

</details>

<details>
<summary>Pista 4</summary>

Traza éxito, ausencia y error de apertura por separado; después compara creación de nota y fallo antes de crear documento.

</details>

<a id="recuperacion-4"></a>

### Recuperación del módulo 4

Cuenta desde que completes el módulo y evaluación.

- 24 h: datos Sol/0, Sol/2; consulta Sol y Nada; diseña texto para la nota temporal.
- 7 días: datos D'Hoja/0, D'Hoja/3; prueba D'Hoja y un error de conexión; decide cierre de recursos.
- 30 días: datos Pan/0, Sal/7, Pan/5. Un programa concatena texto en SQL y cierra el Word que estaba abierto. Corrige ambos y prueba Pan, Sal y Ausente.

[Rectifica después](RECTIFICA-EVALUACIONES.md#recuperacion-4).

<a id="evaluacion-final"></a>

## Evaluación final de la ruta

[Volver al cierre](../capitulos/17-practicas-avanzadas.md) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectifica](RECTIFICA-EVALUACIONES.md#evaluacion-final) · [Refuerzo](../capitulos/17-practicas-avanzadas.md)

Datos con encabezados Categoria/Importe: Norte/2, Sur/7, Norte/2, Sur/0, Norte/6. Agrega Sur/5 en fila 7 de copia. Entrega macro con SumIf, tabla dinámica de Suma y gráfico; verifica totales y recuentos antes/después, comprueba que las filas originales permanecen y documenta el cambio de origen. Criterios esenciales: preservar datos, suma no recuento, conservar cero y repetición, actualizar origen.

Intenta sin ayuda; anota predicciones, alternativa defectuosa y reparación, instrucciones y entorno. Se permite consultar capítulos; después del intento abre pistas o rectificación y registra ayuda. Usa la rúbrica de 100 puntos y 80 orientativo con todos los esenciales. Autonomía 0–4 y entorno se registran aparte.

**Recuperación final (24 h tras completar):** X/0,Y/4,X/8; suma y recuento por grupo. **7 días:** A/1,B/4,A/1,B/0; agrega A/8. Contrasta sumas y recuentos.

**30 días:** X/2,Y/3,X/2; agrega Y/7. Informe usa Contar y origen inicial. Explica dos correcciones, preserva filas y calcula nuevo total.

[Rectifica después](RECTIFICA-EVALUACIONES.md#evaluacion-final).
