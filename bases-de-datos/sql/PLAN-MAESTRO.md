# Plan Maestro · SQL desde cero

[Portada](README.md) · [Capítulos](capitulos/README.md)

[Preparación auxiliar del entorno SQLite](PREPARA-TU-ENTORNO.md): prerrequisito del capítulo 01 (no suma al catálogo).

El [índice del libro de referencia](https://goalkicker.com/SQLBook/) orienta la ruta. Los números entre paréntesis corresponden al libro. Los ejercicios, textos y diagramas son propios.

| N.º | Capítulo y referencia | Estado |
|---|---|---|
| 01 | [Elige columnas de una tabla](capitulos/01-elige-columnas-de-una-tabla.md) (1, 5 y 6) | Publicado |
| 02 | [Nombra columnas y entiende los tipos y NULL](capitulos/02-nombra-columnas-tipos-y-null.md) (2–4) | Publicado |
| 03 | [Ordena y filtra resultados](capitulos/03-ordena-y-filtra-resultados.md) (8–13) | Publicado |
| 04 | [Agrupa filas y filtra grupos](capitulos/04-agrupa-y-filtra-grupos.md) (7, 13, 39–43) | Publicado |
| 05 | [Combina y compara conjuntos](capitulos/05-combina-conjuntos.md) (15 y 24) | Publicado |
| 06 | [Relaciona tablas sin perder filas](capitulos/06-relaciona-tablas-sin-perder-filas.md) (['Equipos y solicitudes', 'Cruza por el ID', 'Detecta equipos sin filas']) | Publicado |
| 07 | [Pregunta si existe una fila relacionada](capitulos/07-pregunta-si-existe-una-fila.md) (['Recorre un equipo', 'Busca coincidencias', 'Conserva sí o no']) | Publicado |
| 08 | [Crea y puebla tablas de práctica](capitulos/08-crea-y-puebla-tablas-de-practica.md) (20–21,25–26,49) | Publicado |
| 09 | [Edita y revierte en una transacción](capitulos/09-edita-y-revierte-en-una-transaccion.md) (19,29–33,56) | Publicado |
| 10 | [Ordena y detecta duplicados](capitulos/10-ordena-y-detecta-duplicados.md) (https://www.sqlite.org/windowfunctions.html) | Publicado |
| 11 | [Consulta vistas e inspecciona planes](capitulos/11-consulta-vistas-e-inspecciona-planes.md) (https://www.sqlite.org/eqp.html) | Publicado |
| 12 | [Consulta con parámetros y permisos mínimos](capitulos/12-consulta-con-parametros-y-permisos-minimos.md) (14,22–23,27–28,34–35,51,53–55,58–62) | Publicado |
| 13 | [Práctica fácil: lista préstamos](capitulos/13-practica-facil-lista-prestamos.md) (práctica integradora) | Publicado |
| 14 | [Práctica intermedia: informes multi-tabla](capitulos/14-practica-intermedia-informes-multi-tabla.md) (práctica integradora) | Publicado |
| 15 | [Práctica avanzada: auditoría reproducible de préstamos](capitulos/15-practica-avanzada-auditoria-reproducible-de-prestamos.md) (práctica integradora) | Publicado |

**Pendiente** indica orden, no fecha. Los tres ejercicios integradores cierran la ruta con enunciado, pistas y solución separados.

**Capítulo 01:** Ejecutado en SQLite 3.55.0: se comprobaron las filas y ambos órdenes.

**Capítulos 04–05:** Ejecutados en SQLite 3.55.0; siete comprobaciones entre ambos. No se probaron otros motores.

**Capítulos 06–07:** Seis comprobaciones ejecutadas en SQLite 3.55.0.

**Capítulos 08–09:** Siete resultados comprobados en SQLite 3.55.0. No se probaron otros motores.

**Capítulos 10–11:** Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.

**Capítulos 12–13:** Ocho resultados comprobados en SQLite 3.55.0 mediante enlace de parámetros y consultas en memoria; revisión documental de la CLI y otros motores.

**Capítulo 14:** Ejecutado en SQLite 3.55.0 en memoria: 5 resultados de ejemplo y práctica comprobados. No se probaron otros motores.

**Capítulo 15:** Ejecutado en SQLite 3.55.0 en memoria: 11 resultados de ejemplo y práctica comprobados. No se probaron otros motores.

## Evaluación acumulativa por módulos

[Abre los tres retos de evaluación (01–04, 05–09 y 10–15)](EVALUACIONES-POR-MODULOS.md) · [Rectifica después de tu intento](practicas/rectifica-evaluaciones-modulos.md). Son controles de aprendizaje separados de los capítulos y no cambian su numeración.

## Recorrido recomendado de aprendizaje 3.2

[Preparación desde cero](PREPARA-TU-ENTORNO.md) · [Mapa de dependencias y evidencias](DEPENDENCIAS-APRENDIZAJE.md)

Avanza por cada tramo y prueba el encargo antes de continuar: [Evaluación 01–04](EVALUACIONES-POR-MODULOS.md#módulo-1) · [Evaluación 05–09](EVALUACIONES-POR-MODULOS.md#módulo-2) · [Evaluación 10–15](EVALUACIONES-POR-MODULOS.md#módulo-3). Si falta el motor, practica en modalidad conceptual; registra la ejecución como pendiente. Las evaluaciones no restringen la navegación ni cambian la numeración.

**Contraprueba 3.2 (27/12/2026):** [módulo 1](EVALUACIONES-POR-MODULOS.md#módulo-1) distingue valor interior, límite, superior y ausencia dentro del grupo de música. Los dos conjuntos de datos se comprobaron literalmente y se contrastaron seis variantes incorrectas por conjunto; consulta la [rectificación y evidencia](practicas/rectifica-evaluaciones-modulos.md#módulo-1). Sin cambio de numeración ni acreditación pedagógica. También se reforzó [el repaso de 03](capitulos/03-ordena-y-filtra-resultados.md) con un valor interior, una preparación literal y tres controles negativos separados.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
