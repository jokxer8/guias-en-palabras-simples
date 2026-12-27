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

**Criterios de aceptación:** Entrega consultas, predicciones, DDL y filas. Prueba cantidad negativa, ID ya utilizado y actividad NULL; confirma solo válidos. No utilices esquemas reales, ni cambies autocommit en otros entornos.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

## Módulo 2
**Capítulos 05–08 · Registro de inscripciones a clubes**

Con CTE ficticias, clubes 1=Arte, 2=Lectura, 3=Debate; inscripciones 101 en Arte con 8 cupos, 102 en Arte con 6, 103 en Debate con 4. Compara INNER y LEFT JOIN, resume cantidad y promedio por club con inscripciones y ordena detalle con ventana. En tabla nueva de laboratorio confirma dos filas (101,8),(102,6); suma 1 a 101, crea marca, elimina 102, retrocede a marca y finalmente revierte transacción. Calcula en bloque PL/SQL las 3 mesas de 4 sillas más 2 extras.

**Criterios de aceptación:** Entrega consultas y predicciones, tabla de estados antes/después de ambas reversiones y salida del bloque; conserva filas originales. Desactiva autocommit en práctica y evita DDL durante transacción.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

## Cómo valorar el resultado

Asigna 0 (pendiente o incorrecto), 1 (parcial/con ayuda) o 2 (correcto, autónomo y verificable) en comprensión, resolución, comprobaciones y explicación. Conserva las cuatro notas y la evidencia que justifica cada una; revisa cualquier criterio de seguridad antes de continuar. No equivale a certificación profesional. Repite una variante a las 24 horas, otra a los 7 días y una transferencia a los 30 días.

[Guía de rúbricas](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Metodología](../../../docs/educacion/METODOLOGIA-EDUCATIVA.md)
