# 26 · Proyecto: mantén una entrega después de publicarla

[Anterior](25-escribe-notas-de-version-verificables.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](27-practicas-faciles-sigue-el-rastro-de-un-cambio.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras reporte, propuesta y mantenimiento.

Versión de mantenimiento corrige una entrega previa; problema, cambio, prueba y etiqueta deben enlazarse; revisión no sustituye ejecución.

**Predice antes de comprobar:** Predice qué pasa si etiqueta apunta a antes del arreglo.

Entregaste una guía. Después una lectora te avisó de que el botón «Empezar» abre el archivo equivocado. Tu tarea no es solo corregir el enlace: es dejar claro cuál entrega contiene la corrección.

Publicar un arreglo en `main` y entregar una versión con ese arreglo son momentos distintos. Vas a unir la ficha del problema, la propuesta revisada, el resultado de la prueba y la etiqueta que permite recuperar el contenido exacto con el enlace corregido.

## ¿Por qué?
Una corrección en la rama principal no cambia el contenido que alguien ya descargó de una entrega anterior.

## ¿Para qué?
Conectar reporte, propuesta, comprobación y entrega de mantenimiento permite seguir el problema de principio a fin. Una **entrega de mantenimiento** corrige una entrega anterior sin añadir funciones ajenas a la incidencia.

## ¿Cómo?

![REPORTE: El enlace falla; PROPUESTA: Solo un cambio; COMPROBACIÓN: El enlace abre; ENTREGA: Versión del arreglo](../assets/26-esquema.svg)

```text
Reporte #N → propuesta de cambio → prueba → fusión → notas de mantenimiento
  qué falla      cuál enlace        abre      commit       desde qué versión
                  se corrige         bien     exacto       está corregido
```

1. En un repositorio privado de práctica, crea `inicio.md` y `actividad.md` con contenido ficticio. La versión inicial del README debe apuntar «Empezar» a `actividad.md` en vez de `inicio.md`. Registra el commit inicial para la comparación; si ya existe una etiqueta de práctica, consérvala.
2. Abre un reporte de error (*issue*) con tres datos: dónde está «Empezar», qué archivo abre y qué archivo debía abrir. Anota el número.
3. Desde una rama, cambia solo el destino a `inicio.md`. Abre una propuesta de cambio (*pull request*) hacia la rama predeterminada. Enlaza el reporte con `Fixes #N`, sustituyendo `N` por el número real. Antes de fusionar, abre el README desde la rama de la propuesta y prueba el enlace. Si existe una comprobación automática, revisa el resultado sin sustituir esa prueba.
4. Sigue las reglas del repositorio. Si puedes fusionar, vuelve a probar el enlace en la rama de destino; comprueba el reporte y anota el identificador del commit integrado. Si no puedes fusionar, registra ese límite, no te saltes protecciones.
5. Prepara un borrador de notas de mantenimiento: «Empezar ahora abre inicio.md», enlace al reporte, enlace a la propuesta, commit del arreglo y comprobación. No publiques el ejercicio en un proyecto real.

## ¿Cuándo usarlo?
Cuando se encuentra un defecto después de una entrega, incluso si es solo de documentación. Si todavía no hubo fusión o publicación, preséntalo como borrador, no como corrección ya disponible.

**Ponlo a prueba:** Imagina que la nueva etiqueta sigue apuntando al registro anterior al arreglo. Explica qué evidencias podrían verse bien y qué comprobación descubriría el error al abrir la entrega.

## Comprueba el resultado
Desde el commit inicial, el enlace todavía va al destino equivocado. Desde la corrección, va a `inicio.md`. Tus notas permiten recorrer reporte → propuesta → commit sin adivinar números. Si usaste `Fixes #N` y fusionaste a la rama predeterminada, comprueba también que el reporte se cerró.

## Un paso más
En un repositorio real, distingue «fusionado» de «entregado». Si las notas están en borrador, aún no tienes una nueva entrega accesible para tus lectores.

**Fuentes:** [Vincular una propuesta a un reporte](https://docs.github.com/es/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) y [gestionar publicaciones](https://docs.github.com/es/repositories/releasing-projects-on-github/managing-releases-in-a-repository), GitHub Docs.

## Tres retos independientes

Errata «gúia», esperado «guía». Maqueta issue1, PR2, revisión B, borrador v0.2. Para el difícil v1 apunta A y prueba verde corresponde a B.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Plantea fix para errata y prueba de texto. **Aceptación:** Redacta la errata, su arreglo y un criterio que permita comprobar el texto corregido.

### Intermedia · transfiere

Ordena reporte, cambio, prueba y borrador de entrega. **Aceptación:** Ordena las cuatro piezas de evidencia y explica cómo se sigue cada enlace o referencia.

### Difícil · decide

Revisión verde pero etiqueta antigua; decide si publicas. **Aceptación:** Contrasta revisión de la comprobación y destino de la etiqueta antes de decidir si la entrega está lista.

**Diagnóstico:** Si issue se cerró pero archivo de Release es antiguo, revisa referencia.

[Pistas graduales](../practicas/26-pistas-3-0.md) · [Rectifica tu solución](../practicas/26-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Corrige maqueta «calendrio» a «calendario»; prueba texto exacto.
- 7 días: Reporte 1, cambio PR 3, prueba revisión X y borrador v1; ordena evidencias.
- 30 días: Etiqueta v1 apunta A; revisión B verde contiene arreglo. Decide si el arreglo está entregado.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 21–26](../EVALUACION-ACUMULATIVA.md#tramo-21-26). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar mantenimiento, regresión, revisión nueva y etiqueta y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](21-agrupa-trabajo-para-una-entrega-con-hitos.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 27](27-practicas-faciles-sigue-el-rastro-de-un-cambio.md).
