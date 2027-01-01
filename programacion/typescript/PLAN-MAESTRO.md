# Plan Maestro · TypeScript desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**18 publicados · 0 pendientes.** No necesitas conocimientos previos.

Ruta original adaptada al [índice Notes for Professionals de GoalKicker](https://goalkicker.com/TypeScriptBook2/) de 2018; números de referencia en la última columna. Se contrasta con la [documentación oficial](https://www.typescriptlang.org/docs/handbook/intro.html). Los ejemplos y diagramas son originales; las tecnologías históricas se distinguen de las prácticas actuales.

| Capítulo | Tema | Comprueba que puedes… | Estado | Capítulos del libro |
|---:|---|---|---|---|
| 01 | [JavaScript, TypeScript y primer programa](capitulos/01-entorno-y-primer-programa.md) | Distinguir editor, comprobación, JavaScript generado y salida. | Publicado | 1–2, 20 |
| 02 | [Variables y tipos básicos](capitulos/02-variables-y-tipos-basicos.md) | Detectar asignaciones incompatibles y calcular un total. | Publicado | 3, 13 |
| 03 | [Arrays, tuplas y literales](capitulos/03-arrays-tuplas-y-literales.md) | Distinguir listas y posiciones con tipos. | Publicado | 4, 3 |
| 04 | [Condiciones, uniones, null y estrechamiento](capitulos/04-condiciones-uniones-null-y-estrechamiento.md) | Tratar casos de tipos alternativos y datos ausentes. | Publicado | 11–12 |
| 05 | [Funciones y retorno](capitulos/05-funciones-y-retorno.md) | Definir parámetros y resultado comprobable. | Publicado | 6 |
| 06 | [Objetos e interfaces](capitulos/06-objetos-e-interfaces.md) | Describir una estructura de datos. | Publicado | 9 |
| 07 | [Clases y composición](capitulos/07-clases-y-composicion.md) | Crear objetos que colaboren. | Publicado | 7 |
| 08 | [Genéricos](capitulos/08-genericos.md) | Conservar el tipo al reutilizar una función. | Publicado | 10 |
| 09 | [Enumeraciones y guardas](capitulos/09-enumeraciones-y-guardas.md) | Limitar estados y refinar tipos. | Publicado | 5, 12 |
| 10 | [Módulos](capitulos/10-modulos.md) | Separar y reutilizar una función importada. | Publicado | 15 |
| 11 | [Configuración tsc y tsconfig estricto](capitulos/11-configuracion-tsc-y-tsconfig-estricto.md) | Compilar un proyecto con comprobación estricta. | Publicado | 20–21, 28 |
| 12 | [Dependencias y tipos declarados](capitulos/12-dependencias-y-tipos-declarados.md) | Leer una declaración y verificar compatibilidad. | Publicado | 14, 16, 19 |
| 13 | [Compilación y panorama web](capitulos/13-compilacion-y-panorama-web.md) | Reconocer herramientas y rutas web; RequireJS, AngularJS y SystemJS como históricos. | Publicado | 17, 22–26 |
| 14 | [Decoradores y mixins](capitulos/14-decoradores-y-mixins.md) | Distinguir sintaxis histórica y moderna de decoradores y composición. | Publicado | 8, 18 |
| 15 | [Depuración y pruebas](capitulos/15-depuracion-y-pruebas.md) | Distinguir fallo de tipo y de comportamiento; TSLint histórico. | Publicado | 27, 29–30 |
| 16 | [Prácticas fáciles](capitulos/16-practicas-faciles.md) | Resolver operaciones, variables y listas tipadas. | Publicado | Síntesis 01–05 |
| 17 | [Prácticas intermedias](capitulos/17-practicas-intermedias.md) | Combinar objetos, clases y funciones genéricas. | Publicado | Síntesis 06–12 |
| 18 | [Prácticas avanzadas](capitulos/18-practicas-avanzadas.md) | Organizar proyecto, comprobar tipos y probar comportamiento. | Publicado | Síntesis 13–15 |

Las prácticas finales son distintas entre sí y tienen pistas y soluciones en archivos separados. El cierre editorial no implica validación de ejecución ni aprendizaje.

## Registro de validación

Revisión documental del 27 de diciembre de 2026 sobre los ocho capítulos publicados, sus 16 archivos de pistas y rectificación, nueve SVG, portada e índice. Los siguientes resultados corresponden a pruebas registradas en las publicaciones anteriores; no son nuevas ejecuciones de `tsc` ni evidencias de aprendizaje observado.

| Tramo | Comportamiento ejecutado anteriormente | Compilación, diagnósticos estáticos y Playground |
|---|---|---|
| 01 | 3 salidas JavaScript en memoria, Node.js 24.24.0 | Pendientes |
| 02 | 4 salidas con evaluación TypeScript sin comprobación de tipos, Node.js 24.24.0 | Pendientes |
| 03–04 | 14 resultados equivalentes JavaScript en V8; total compartido | Pendientes |
| 05–06 | 12 resultados equivalentes JavaScript en V8; total compartido | Pendientes |
| 07–08 | 7 y 9 resultados equivalentes JavaScript en V8 | Pendientes |

Antes de afirmar validación estática, registra la versión instalada de `tsc`, el archivo exacto probado, los casos válidos y los diagnósticos de los casos inválidos, con su estado de salida. Una ejecución de JavaScript solo demuestra el comportamiento bajo los datos comprobados. Node.js puede eliminar tipos durante su ejecución sin comprobarlos: [documentación oficial de Node.js 24](https://nodejs.org/docs/latest-v24.x/api/typescript.html). Para impedir emitir un archivo nuevo si hay errores, usa [`--noEmitOnError`](https://www.typescriptlang.org/tsconfig/noEmitOnError.html); no ejecutes un archivo antiguo tras un fallo.

**Validación pedagógica:** pendiente. Los ocho capítulos contienen ejemplos, actividades y pistas/rectificación separadas. Las actividades independientes, la recuperación espaciada y evaluaciones están integradas; su eficacia observada permanece pendiente. La publicación y las pruebas registradas no demuestran una competencia profesional.


## Aprendizaje acumulativo 3.2

Los capítulos publicados incorporan actividades diferenciadas, pistas progresivas y repaso. Cada módulo se enlaza abajo desde su capítulo de cierre. Conserva tus predicciones y pruebas; la revisión editorial no acredita aprendizaje ni sustituye la ejecución pendiente.

## Recorrido y comprobación 3.2

[Matriz de conocimientos y dependencias](MATRIZ-CONOCIMIENTOS.md) · [Rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

| Tramo | Evaluación inicial | Para continuar |
|---|---|---|
| 01–04 · [cierre](capitulos/04-condiciones-uniones-null-y-estrechamiento.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [Siguiente tramo](capitulos/05-funciones-y-retorno.md) si puedes explicar y resolver; si no, refuerza desde [el capítulo 01](capitulos/01-entorno-y-primer-programa.md). |
| 05–08 · [cierre](capitulos/08-genericos.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [Siguiente tramo](capitulos/09-enumeraciones-y-guardas.md) si puedes explicar y resolver; si no, refuerza desde [el capítulo 05](capitulos/05-funciones-y-retorno.md). |
| 09–12 · [cierre](capitulos/12-dependencias-y-tipos-declarados.md) | [Módulo 3](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) | [Siguiente tramo](capitulos/13-compilacion-y-panorama-web.md) si puedes explicar y resolver; si no, refuerza desde [09](capitulos/09-enumeraciones-y-guardas.md). |
| 13–15 · [cierre](capitulos/15-depuracion-y-pruebas.md) | [Módulo 4](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) | [Prácticas finales](capitulos/16-practicas-faciles.md) si puedes explicar y resolver; si no, refuerza desde [13](capitulos/13-compilacion-y-panorama-web.md). |

El recorrido no bloquea el acceso. Las evaluaciones comprueban el alcance publicado, no certifican nivel profesional ni resultados de estudiantes.

[Pruebas técnicas 3.1: casos realmente ejecutados y límites](VALIDACION-3.1.md).

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.

**28/12/2026 · 3.2:** capítulos 09–10, seis prácticas, 24 pistas y rectificaciones separados. El módulo 3 está en curso, sin evaluación acumulativa hasta su cierre. Revisión documental realizada; consulta [el registro de pruebas](VALIDACION-2026-12-28.md); entorno y aprendizaje real distinguidos.

**29/12/2026 · 3.2:** 11–12 publicados; módulo 3 cerrado editorialmente. Consulta [evidencia de la tanda](VALIDACION-2026-12-29.md).

**30/12/2026 · 3.2:** 13–14 publicados; módulo 4 en desarrollo (cierra en 15). [Registro de evidencia](VALIDACION-2026-12-30.md).

**31/12/2026 · 3.2:** 15–16 publicados; módulo 4 cerrado editorialmente y práctica fácil disponible. [Registro de evidencia](VALIDACION-2026-12-31.md).

**01/01/2027 · 3.2:** recorrido editorial finalizado (18/18); prácticas intermedia y avanzada, pistas y rectificaciones. [Registro de evidencia](VALIDACION-2027-01-01.md).
