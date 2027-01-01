# Plan Maestro · MongoDB desde cero

[Portada](README.md) · [Capítulos](capitulos/README.md)

El [índice del libro de referencia](https://goalkicker.com/MongoDBBook/) orienta este recorrido. Los números entre paréntesis corresponden a capítulos del libro; las explicaciones, diagramas y ejercicios son propios. Las tecnologías históricas se revisarán como panorama, no como recomendaciones actuales. Contrasta siempre con la [documentación oficial](https://www.mongodb.com/docs/manual/).

| N.º | Capítulo y referencia | Estado |
|---|---|---|
| 01 | [Documentos, colecciones y conexión local](capitulos/01-documentos-colecciones-y-conexion-local.md) (1, 3) | Publicado |
| 02 | [Inserta y consulta documentos](capitulos/02-inserta-y-consulta-documentos.md) (2, 4, 6) | Publicado |
| 03 | [Filtra documentos y proyecta campos](capitulos/03-filtra-documentos-y-proyecta-campos.md) (4) | Publicado |
| 04 | [Actualiza documentos con operadores](capitulos/04-actualiza-documentos-con-operadores.md) (2, 5) | Publicado |
| 05 | [Crea condicionalmente con upsert y elimina datos desechables](capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) (2, 6) | Publicado |
| 06 | [Modela colecciones e inspecciona metadatos](capitulos/06-modela-colecciones-e-inspecciona-metadatos.md) (3, 7) | Publicado |
| 07 | [Agrupa mediante etapas](capitulos/07-agrupa-mediante-etapas.md) (8) | Publicado |
| 08 | [Índices y planes de consulta](capitulos/08-indices-y-planes-de-consulta.md) (9) | Publicado |
| 09 | [Operaciones por lotes](capitulos/09-operaciones-por-lotes.md) (10) | Publicado |
| 10 | [Datos geográficos y motores de almacenamiento: panorama](capitulos/10-datos-geograficos-y-motores-de-almacenamiento.md) (11–12) | Publicado |
| 11 | [Conecta una aplicación y distingue resultados](capitulos/11-conecta-una-aplicacion-y-distingue-resultados.md) (13–14; Java panorámico, Python con base previa) | Publicado |
| 12 | [Réplica, partición y disponibilidad](capitulos/12-replica-particion-y-disponibilidad.md) (15–17) | Publicado |
| 13 | [Autenticación, autorización y TLS](capitulos/13-autenticacion-autorizacion-y-tls.md) (18–21) | Publicado |
| 14 | [Copia, restauración y actualización](capitulos/14-copia-restauracion-y-actualizacion.md) (22–23) | Publicado |
| 15 | [Práctica fácil: consulta un catálogo](capitulos/15-practica-facil-consulta-un-catalogo.md) (integradora) | Publicado |
| 16 | [Práctica intermedia: agrupación y modelo](capitulos/16-practica-intermedia-agrupacion-y-modelo.md) (integradora) | Publicado |
| 17 | [Práctica avanzada: recuperación y permisos](capitulos/17-practica-avanzada-recuperacion-y-permisos.md) (integradora) | Publicado |

**Pendiente** indica orden, no fecha. Los tres ejercicios integradores cierran la ruta con enunciado, pistas y solución separados.

**Capítulos 01–17:** referencias oficiales cotejadas; ejecución en motor desechable pendiente. Los resultados indicados son esperados.


**Empieza aquí:** [preparación desde cero](PREPARA-TU-ENTORNO.md). Distingue la modalidad conceptual de un laboratorio autorizado. No necesitas instalar software para aprender los primeros conceptos; la ejecución sin entorno queda pendiente.

## Evaluaciones acumulativas 3.0

[Resuelve los módulos aquí](evaluaciones/EVALUACIONES.md). Los ejercicios combinan contenidos de la secuencia publicada, con criterios y casos distintos de los ejemplos; sus soluciones permanecen separadas. No modifican la numeración ni acreditan nuevas ejecuciones. Módulos disponibles: 01–04, 05–08, 09–12, 13–14. Las prácticas finales 15–17 integran las capacidades de los cuatro módulos y mantienen sus propias rectificaciones.

## Recorrido recomendado de aprendizaje 3.2

[Preparación desde cero](PREPARA-TU-ENTORNO.md) · [Mapa de dependencias y evidencias](DEPENDENCIAS-APRENDIZAJE.md)

Avanza por cada tramo y prueba el encargo antes de continuar: [Evaluación 01–04](evaluaciones/EVALUACIONES.md#módulo-1) · [Evaluación 05–08](evaluaciones/EVALUACIONES.md#módulo-2) · [Evaluación 09–12](evaluaciones/EVALUACIONES.md#módulo-3) · [Evaluación 13–14](evaluaciones/EVALUACIONES.md#módulo-4). Si falta el motor, practica en modalidad conceptual; registra la ejecución como pendiente. Las evaluaciones no restringen la navegación ni cambian la numeración.

**Contraprueba 3.2 (27/12/2026):** [capítulo 03](capitulos/03-filtra-documentos-y-proyecta-campos.md) distingue disponibilidad y límite por separado. [Verificador de trazas](practicas/verificar_filtros_03.py) reproduce el razonamiento sobre los datos ficticios en Python; ejecutar MongoDB sigue pendiente.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
