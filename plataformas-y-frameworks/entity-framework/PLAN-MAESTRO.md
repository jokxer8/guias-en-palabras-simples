# Plan Maestro · Entity Framework 6 desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**16 publicados · 0 pendientes.** No necesitas conocimientos previos: cada término se presenta antes del primer ejemplo. Representar datos con clases, consultar y guardar datos ficticios con EF6, comprobar el modelo y aprender a mantenerlo.

| Capítulo | Tema | Comprueba que puedes… | Índice de referencia | Estado |
|---:|---|---|---|---|
| 01 | [Distingue entidad, contexto y ORM](capitulos/01-distingue-entidad-contexto-y-orm.md) | Distinguir entidad, conjunto, contexto y motor. | 1 | Publicado |
| 02 | [Crea tu primer modelo y consulta local](capitulos/02-crea-tu-primer-modelo-y-consulta.md) | Crear una base de laboratorio única y recuperar la fila guardada. | 1, 4, 12 | Publicado |
| 03 | [Comprende convenciones y anotaciones](capitulos/03-comprende-convenciones-y-anotaciones.md) | Predecir la clave y contrastar cómo se mapea una propiedad. | 2, 3 | Publicado |
| 04 | [Define reglas con Fluent API](capitulos/04-define-reglas-con-fluent-api.md) | Definir una restricción y comprobar su efecto. | 7, 17 | Publicado |
| 05 | [Relaciona entidades uno a muchos y uno a uno](capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) | Representar relaciones y detectar un dato huérfano. | 8, 9 | Publicado |
| 06 | [Modela muchos a muchos y herencia](capitulos/06-modela-muchos-a-muchos-y-herencia.md) | Explicar una relación múltiple y sus tablas de unión. | 6, 9 | Publicado |
| 07 | [Aplica migraciones con respaldo](capitulos/07-aplica-migraciones-con-respaldo.md) | Inspeccionar una migración antes de aplicarla a una copia. | 5 | Publicado |
| 08 | [Consulta, proyecta y distingue seguimiento](capitulos/08-consulta-proyecta-y-distingue-seguimiento.md) | Consultar solo los campos requeridos y distinguir seguimiento. | 13 | Publicado |
| 09 | [Gestiona cambios, estados y transacciones](capitulos/09-gestiona-cambios-estados-y-transacciones.md) | Verificar una transacción en datos desechables. | 14, 15 | Publicado |
| 10 | [Carga relaciones y evita consultas repetidas](capitulos/10-carga-relaciones-y-evita-consultas-repetidas.md) | Comparar consultas y detectar repetición evitables. | 16 | Publicado |
| 11 | [Genera modelos desde una base y usa tipos complejos](capitulos/11-genera-modelos-desde-una-base-y-usa-tipos-complejos.md) | Inspeccionar un modelo generado sin cambiar una base real. | 10–12 | Publicado |
| 12 | [Distingue proveedores y mapeos avanzados](capitulos/12-distingue-proveedores-y-mapeos-avanzados.md) | Verificar compatibilidad de proveedor y explicar mapeos. | 18–21 (según proveedor y compatibilidad) | Publicado |
| 13 | [Mide rendimiento y prueba reglas](capitulos/13-mide-rendimiento-y-prueba-reglas.md) | Medir una consulta de laboratorio y documentar pruebas. | 22, 23 | Publicado |
| 14 | [Prácticas fáciles](capitulos/14-practicas-faciles.md) | Resolver casos de entidad y consulta con pistas separadas. | Síntesis 1–4 | Publicado |
| 15 | [Prácticas intermedias](capitulos/15-practicas-intermedias.md) | Combinar relaciones y cambios controlados. | Síntesis 5–10 | Publicado |
| 16 | [Prácticas avanzadas](capitulos/16-practicas-avanzadas.md) | Entregar un modelo verificable, consultas, pruebas y documentación. | Síntesis 11–13 | Publicado |

El recorrido se inspira en el [índice público de GoalKicker](https://goalkicker.com/EntityFrameworkBook/), con temas reorganizados por prerrequisitos y ejemplos propios. Se consulta la [documentación oficial](https://learn.microsoft.com/en-us/ef/ef6/) por capítulo; los apartados históricos se marcan como panorama y no se enseñan como recomendaciones actuales. Las tres prácticas finales tienen enunciados, pistas y soluciones en archivos separados. Las pendientes indican el orden del aprendizaje, no una fecha. La validación documental es distinta de la ejecución.


## Recorrido acumulativo 3.2

[Preparación inicial: lectura o laboratorio](PREPARA-TU-ENTORNO.md)

Consulta la [matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.csv) para identificar conceptos centrales, requisitos y evaluación prevista.

- Capítulos 01–04 → [evaluación del módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) → [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).
- Capítulos 05–08 → [evaluación del módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) → [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).

- Capítulos 09–13 → [evaluación del módulo 3](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) → [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-3).

Las pruebas se registran con entorno y resultados; si faltan herramientas, conserva la predicción documental y marca la ejecución pendiente.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
