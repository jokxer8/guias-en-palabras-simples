# Plan Maestro · AngularJS desde cero

[← Plataformas y frameworks](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**12 publicados · 10 pendientes.** Lectura de legado desde cero; no instalación ni nuevos sistemas públicos con AngularJS.

| Capítulo | Tema | Comprueba que puedes… | Índice de referencia | Estado |
|---:|---|---|---|---|
| 01 | [Reconoce AngularJS y el legado](capitulos/01-reconoce-angularjs-y-el-legado.md) | Distinguir tecnología histórica, evidencia de versión y entorno seguro. | 1,44 | Publicado |
| 02 | [Relaciona módulos, controladores y vistas](capitulos/02-relaciona-modulos-controladores-y-vistas.md) | Trazar el dato desde un controlador hasta el texto; diagnosticar nombres incompatibles. | 2,7,8,14 | Publicado |
| 03 | [Reconoce componentes y sus alias](capitulos/03-reconoce-componentes-y-sus-alias.md) | Reconocer instancia, alias y plantilla de un componente. | 3,15,16 | Publicado |
| 04 | [Lee directivas de presentación e interacción](capitulos/04-lee-directivas-de-presentacion-e-interaccion.md) | Predecir qué se muestra y qué cambia por acción. | 4,5,26 | Publicado |
| 05 | [Clases, estilos, opciones y plantillas](capitulos/05-clases-estilos-opciones-y-plantillas.md) | Identificar estado visual y mantener legibilidad. | 4,25,27,28 | Publicado |
| 06 | [Directivas personalizadas y ngModelController](capitulos/06-directivas-personalizadas-y-ngmodelcontroller.md) | Leer el contrato de una directiva sin cargar una dependencia externa. | 6,13 | Publicado |
| 07 | [Filtros y funciones auxiliares](capitulos/07-filtros-y-funciones-auxiliares.md) | Distinguir transformación de presentación y dato original. | 9,10,12,34 | Publicado |
| 08 | [Scope, digest, watch, enlaces y eventos](capitulos/08-scope-digest-watch-enlaces-y-eventos.md) | Rastrear qué ámbito contiene un dato y cuándo cambia la vista. | 7,21,35,36 | Publicado |
| 09 | [Servicios, factories y constantes](capitulos/09-servicios-factories-y-constantes.md) | Separar funciones compartidas de controladores. | 11,17,18 | Publicado |
| 10 | [Inyección, providers y decoradores](capitulos/10-inyeccion-providers-y-decoradores.md) | Explicar cómo se obtiene una dependencia. | 20,30,31 | Publicado |
| 11 | [Datos compartidos y bindings @, <, =, &](capitulos/11-datos-compartidos-y-bindings.md) | Distinguir entrada, salida y referencia compartida. | 22,29 | Publicado |
| 12 | [Formularios y validación](capitulos/12-formularios-y-validacion.md) | Contrastar entradas válidas e inválidas sin datos reales. | 23 | Publicado |
| 13 | Rutas ngRoute, ng-view y panorama ui-router | Seguir vistas de rutas ficticias, no confundirlas con permisos. | 24,28,33,41 | Pendiente |
| 14 | Promesas $q y $http con backend simulado | Rastrear éxito, error y espera mediante un backend simulado sin red. | 19,38,42 | Pendiente |
| 15 | Tablas, filtros y paginación | Comprobar filtro, página y orden con datos ficticios. | 47 | Pendiente |
| 16 | Almacenamiento de sesión, impresión y comunicación | Explicar límites de sesión e impresión sin datos sensibles. | 32,43,45 | Pendiente |
| 17 | Organización, ES6, TypeScript y build histórico | Inventariar herramientas antiguas sin instalarlas. | 8,12,15,37,39,40 | Pendiente |
| 18 | Perfilado, depuración y pruebas | Diseñar controles que detecten regresiones. | 48–51 | Pendiente |
| 19 | Riesgos, inventario y migración incremental | Proponer migración gradual defendiendo límites y pruebas. | 46,52 | Pendiente |
| 20 | Prácticas fáciles | Resolver lectura y trazas fundamentales con autonomía. | Síntesis 1–8 | Pendiente |
| 21 | Prácticas intermedias | Resolver caso de datos, vistas y estados con pruebas. | Síntesis 9–15 | Pendiente |
| 22 | Prácticas avanzadas | Auditar un legado ficticio y diseñar migración comprobable. | Síntesis 16–19 | Pendiente |

## Recorrido acumulativo 3.2

- 01–02 → [módulo 1: reconocer y rastrear](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1), [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).
- 03–06 → [módulo 2: componentes y directivas](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2), [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).
- 07–11 → [módulo 3](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3): estado, servicios y comunicación; [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-3).
- 12–15 → módulo 4 (en curso, 12 publicado): formularios, rutas y datos simulados.
- 16–19 → módulo 5 (pendiente): mantenimiento y migración.
- 20–22 → prácticas integradoras de dificultad creciente, pendientes, con pistas y rectificaciones separadas.

Los intervalos de módulo comienzan tras su evaluación. Consulta [matriz](MATRIZ-DE-CONOCIMIENTOS.csv), [estándar](../../docs/educacion/ESTANDAR-EDITORIAL.md), [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y [preparación](PREPARA-TU-ENTORNO.md).

Correspondencia temática original con el [índice histórico de 52 capítulos](https://goalkicker.com/AngularJSBook/); no reproducimos el libro ni sugerimos tecnologías sin soporte para producción. AngularJS 1.x carece de soporte oficial desde enero de 2022. Referencia: [documentación oficial histórica](https://docs.angularjs.org/guide); Angular moderno es un itinerario distinto. Estado documental separado de ejecución y competencia individual.

[Registro de verificación y límites](verificacion/README.md), después de las prácticas.
