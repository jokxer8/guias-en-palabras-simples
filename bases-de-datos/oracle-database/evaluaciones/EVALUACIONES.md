# Evaluaciones acumulativas · En palabras simples 3.0

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Prepara datos ficticios diferentes; anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–04 | [Módulo 1](#módulo-1) · Registro ficticio de visitas |
| 05–08 | [Módulo 2](#módulo-2) · Registro de inscripciones a clubes |

## Módulo 1
**Capítulos 01–04 · Registro ficticio de visitas**

En esquema desechable confirma servicio y esquema, consulta con DUAL el importe de 4 entradas a 75 y fecha 2027-02-27+2. Diseña tabla de visitas con identificador único, fecha, actividad no nula y cantidad no negativa; usa secuencia para dos filas válidas, una con 0 y otra con 4.

**Datos y condiciones adicionales:** Define visitas(id,fecha,actividad,cantidad) con PK, actividad NOT NULL y cantidad CHECK >=0 (cantidad NOT NULL si debe conocerse). Usa secuencia nueva para dos filas: fecha 2027-03-01, actividades Lectura y Museo, cantidades 0 y 4. El ID exacto se obtiene de la secuencia.

**Criterios de aceptación:** Entrega consultas, predicciones, DDL y filas. Prueba cantidad negativa, ID ya utilizado y actividad NULL; confirma solo válidos. No utilices esquemas reales, ni cambies autocommit en otros entornos.

**Comprobación exigida:** Pruebas inválidas separadas con fechas y nombres válidos salvo el atributo a evaluar: cantidad -1, ID ya guardado, actividad NULL. Verifica que la válida de cero permanece. Registra resultado 4 entradas a 75, fecha de retorno y formato ISO.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |



**Nueva oportunidad (después de rectificar):** dos filas 2027-04-01 (Danza,2) y (Lectura,0), importe 3×40; fecha 2027-03-30+2. Ejecuta pruebas independientes de -1, ID duplicado y NULL.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](RECTIFICA-EVALUACIONES.md#módulo-1) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 04](../capitulos/04-tablas-claves-restricciones-y-secuencias.md) · [Refuerzo desde el capítulo 01](../capitulos/01-instancia-servicio-esquema-y-conexion.md) · [Siguiente capítulo 05](../capitulos/05-combinaciones-paginacion-y-cte.md)

## Módulo 2
**Capítulos 05–08 · Registro de inscripciones a clubes**

Con CTE ficticias, clubes 1=Arte, 2=Lectura, 3=Debate; inscripciones 101 en Arte con 8 cupos, 102 en Arte con 6, 103 en Debate con 4. Compara INNER y LEFT JOIN, resume cantidad y promedio por club con inscripciones y ordena detalle con ventana. En tabla nueva de laboratorio confirma dos filas (101,8),(102,6); suma 1 a 101, crea marca, elimina 102, retrocede a marca y finalmente revierte transacción. Calcula en bloque PL/SQL las 3 mesas de 4 sillas más 2 extras.

**Datos y condiciones adicionales:** Añade inscripción 104 en Arte con 8 cupos y presenta CTE fuera de orden (104,102,101,103). La ventana ordena cupos descendentes e ID ascendente por club, conserva todas las inscripciones. Para transacción solo tabla nueva de dos filas ya confirmadas como indica enunciado, sin mezclar CTE ni DDL.

**Criterios de aceptación:** Entrega consultas y predicciones, tabla de estados antes/después de ambas reversiones y salida del bloque; conserva filas originales. Desactiva autocommit en práctica y evita DDL durante transacción.

**Comprobación exigida:** Compara cardinalidad de INNER y LEFT; calcula el número de inscripciones, total y promedio por club, y demuestra cómo desempatas 101 y104 de Arte. Comprueba tabla tras cambio a 101=9, tras borrar 102, tras vuelta a marca y rollback final.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |



**Nueva oportunidad (después de rectificar):** clubes 4 Arte,5 Cine,6 Teatro; inscripciones 201/4/5,202/4/5,203/6/3. Tabla transaccional 201=5,202=5: suma 2 a 201, marca, borra 202, revierte parcial y total; bloque 2 mesas de 5 más 1.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](RECTIFICA-EVALUACIONES.md#módulo-2) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 08](../capitulos/08-bloques-plsql-y-variables.md) · [Refuerzo desde el capítulo 05](../capitulos/05-combinaciones-paginacion-y-cte.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
