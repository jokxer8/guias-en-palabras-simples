# Evaluaciones acumulativas · En palabras simples 3.0

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Prepara datos ficticios diferentes; anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–04 | [Módulo 1](#módulo-1) · Colección de material de arte |
| 05–08 | [Módulo 2](#módulo-2) · Informe de reservas de salas |

## Módulo 1
**Capítulos 01–04 · Colección de material de arte**

En mongosh conectado exclusivamente a un motor de prueba selecciona una base nueva. En colección nueva registra cuatro fichas (_id, título, existencias, prestado): 11/Papel/4/false, 12/Pincel/1/false, 13/Tinta/8/true, 14/Lápiz/0/false. Filtra existencias desde 1 hasta 5 sin incluir prestado true; proyecta títulos y existencias. Después presta una unidad de 11 con actualización puntual e inspecciona la misma consulta.

**Criterios de aceptación:** Registra nombre de base, predicción, IDs devueltos, cantidad de documentos antes/después y contadores. No uses datos reales ni filtros vacíos para escritura. Confirma consulta completa al terminar y demuestra que el resto no cambia.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

## Módulo 2
**Capítulos 05–08 · Informe de reservas de salas**

En colecciones nuevas registra autor ficticio (id A1) y reservas con sala/cupo/confirmada: Norte/2/true, Norte/4/true, Sur/3/true y Sur/8/false. Incluye referencia al autor, crea con upsert una reserva nueva de Sur/1/true, repite con mismo ID y cambia cupo a 2 sin sobrescribir sala. Consulta metadatos y agrega solo confirmadas por sala. Compara la misma consulta por sala antes y después de índice y elimina exclusivamente la nueva tras consultar su ID.

**Criterios de aceptación:** Entrega IDs y conteos del upsert, total y número de reservas confirmadas por sala, resultados/métricas del plan, y conteo tras eliminación. No esperes un plan particular; ninguna eliminación fuera del ID de prueba.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

## Cómo valorar el resultado

Asigna 0 (pendiente o incorrecto), 1 (parcial/con ayuda) o 2 (correcto, autónomo y verificable) en comprensión, resolución, comprobaciones y explicación. Conserva las cuatro notas y la evidencia que justifica cada una; revisa cualquier criterio de seguridad antes de continuar. No equivale a certificación profesional. Repite una variante a las 24 horas, otra a los 7 días y una transferencia a los 30 días.

[Guía de rúbricas](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Metodología](../../../docs/educacion/METODOLOGIA-EDUCATIVA.md)
