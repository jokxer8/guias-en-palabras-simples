# TypeScript desde cero

![En palabras simples · TypeScript desde cero](assets/portada-en-palabras-simples.svg)

[← Programación](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** Completada editorialmente · 18 de 18 capítulos publicados.

Empieza desde cero, sin suponer que sabes programar. Aprenderás paso a paso hasta poder construir un programa organizado y comprobar sus reglas de tipos y comportamiento.

## Antes de empezar

Un navegador con conexión permite usar el Playground oficial sin instalación. Para la ruta local, necesitarás un editor, Node.js y el compilador tsc ya disponibles o instalados siguiendo documentación oficial; no se requieren servicios de pago.

## Tu recorrido inicial

![Primer recorrido: prepara el entorno, escribe y verifica el resultado](assets/mapa-01.svg)

**Evidencia para guardar:** tu archivo de práctica, la salida esperada que anotaste antes de ejecutar y el resultado que obtuviste; si solo pudiste leer, registra esa limitación.

## Empieza aquí

1. [JavaScript, TypeScript y primer programa](capitulos/01-entorno-y-primer-programa.md)
2. [Variables y tipos básicos](capitulos/02-variables-y-tipos-basicos.md)

3. [Arrays, tuplas y literales](capitulos/03-arrays-tuplas-y-literales.md)

4. [Condiciones, uniones, null y estrechamiento](capitulos/04-condiciones-uniones-null-y-estrechamiento.md)

5. [Funciones y retorno](capitulos/05-funciones-y-retorno.md)

6. [Objetos e interfaces](capitulos/06-objetos-e-interfaces.md)

7. [Clases y composición](capitulos/07-clases-y-composicion.md)

8. [Genéricos](capitulos/08-genericos.md)

9. [Enumeraciones y guardas](capitulos/09-enumeraciones-y-guardas.md)

10. [Módulos](capitulos/10-modulos.md)

11. [Configuración tsc y tsconfig estricto](capitulos/11-configuracion-tsc-y-tsconfig-estricto.md)

12. [Dependencias y tipos declarados](capitulos/12-dependencias-y-tipos-declarados.md)

13. [Compilación y panorama web](capitulos/13-compilacion-y-panorama-web.md)

14. [Decoradores y mixins](capitulos/14-decoradores-y-mixins.md)

15. [Depuración y pruebas](capitulos/15-depuracion-y-pruebas.md)

16. [Prácticas fáciles](capitulos/16-practicas-faciles.md)

17. [Prácticas intermedias](capitulos/17-practicas-intermedias.md)

18. [Prácticas avanzadas](capitulos/18-practicas-avanzadas.md)

**Recorrido publicado completo:** 18 capítulos. La validación en el entorno y el aprendizaje individual se registran aparte.

**Prueba:** predice el resultado, cambia un dato y explica la diferencia. Cada capítulo tiene una práctica con pistas y rectificación separadas. Consulta el plan completo para ver las tres prácticas finales.

**Validación técnica parcial:** 01: tres comprobaciones de salida JavaScript en Node.js. 02: cuatro comprobaciones de salida con eliminación de tipos en Node.js, sin comprobar tipos. 03–04: 14 verificaciones equivalentes JavaScript. 05–06: 12 comprobaciones equivalentes de valores y ramas en V8 aislado. 07–08: 16 comprobaciones equivalentes JavaScript en V8 aislado. No sumes de nuevo los casos anotados en ambos capítulos de una pareja. La documentación oficial sustenta los ejemplos; compilación con tsc, diagnósticos estáticos y Playground siguen pendientes. La eliminación de anotaciones no equivale a comprobarlas. [Consulta el registro por tramo](PLAN-MAESTRO.md#registro-de-validación).


## Aprendizaje acumulativo 3.2

Los capítulos publicados incorporan actividades diferenciadas, pistas progresivas y repaso. Cada módulo se enlaza abajo desde su capítulo de cierre. Conserva tus predicciones y pruebas; la revisión editorial no acredita aprendizaje ni sustituye la ejecución pendiente.

## Recorrido y comprobación 3.2

Puedes razonar en papel; para comprobar tipos usa el Playground oficial o tsc ya disponible, y para ejecución observa JavaScript generado. Una salida en Node sin comprobación de tipos no sustituye la compilación. No necesitas JavaScript previo ni instalar nada para la ruta de navegador.

[Matriz de conocimientos y dependencias](MATRIZ-CONOCIMIENTOS.md) · [Rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

| Tramo | Evaluación inicial | Para continuar |
|---|---|---|
| 01–04 · [cierre](capitulos/04-condiciones-uniones-null-y-estrechamiento.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [Siguiente tramo](capitulos/05-funciones-y-retorno.md) si puedes explicar y resolver; si no, refuerza desde [el capítulo 01](capitulos/01-entorno-y-primer-programa.md). |
| 05–08 · [cierre](capitulos/08-genericos.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [Siguiente tramo](capitulos/09-enumeraciones-y-guardas.md) si puedes explicar y resolver; si no, refuerza desde [el capítulo 05](capitulos/05-funciones-y-retorno.md). |
| 09–12 · [cierre](capitulos/12-dependencias-y-tipos-declarados.md) | [Módulo 3](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) | [Siguiente tramo](capitulos/13-compilacion-y-panorama-web.md) si puedes explicar y resolver; si no, refuerza desde [09](capitulos/09-enumeraciones-y-guardas.md). |
| 13–15 · [cierre](capitulos/15-depuracion-y-pruebas.md) | [Módulo 4](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) | [Prácticas finales](capitulos/16-practicas-faciles.md) si puedes explicar y resolver; si no, refuerza desde [13](capitulos/13-compilacion-y-panorama-web.md). |

El recorrido no bloquea el acceso. Las evaluaciones comprueban el alcance publicado, no certifican nivel profesional ni resultados de estudiantes.

[Resultados de verificación 3.1](VALIDACION-3.1.md).

[Registro de validación 09–10](VALIDACION-2026-12-28.md): comportamiento de TypeScript y JavaScript equivalente, no certificación de tipos.

**29/12/2026 · 3.2:** 11–12 publicados; módulo 3 cerrado editorialmente. Consulta [evidencia de la tanda](VALIDACION-2026-12-29.md).

**30/12/2026 · 3.2:** 13–14 publicados; módulo 4 en desarrollo (cierra en 15). [Registro de evidencia](VALIDACION-2026-12-30.md).

**31/12/2026 · 3.2:** 15–16 publicados; módulo 4 cerrado editorialmente y práctica fácil disponible. [Registro de evidencia](VALIDACION-2026-12-31.md).

**01/01/2027 · 3.2:** prácticas finales intermedias y avanzadas publicadas. [Registro de evidencia](VALIDACION-2027-01-01.md).
