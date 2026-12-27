# 21 · Agrupa trabajo para una entrega con hitos

[Anterior](20-integra-y-demuestra-tu-entrega.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](22-crea-una-plantilla-para-propuestas-de-cambio.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras Project y Release.

Milestone agrupa issues/PR para objetivo; progreso depende de fichas cerradas; no crea etiqueta ni publicación.

**Predice antes de comprobar:** Predice porcentaje con una de tres fichas cerrada; modifica alcance.

Planeas publicar una versión de práctica, pero entre todas las tarjetas no se ve qué queda por terminar para esa entrega.

En el capítulo 05, el tablero agrupaba tareas por etapa. Ahora seleccionarás qué debe entrar en una entrega. **Hito** es ese grupo de trabajo; **Release** es la entrega ya preparada. Cerrar una de las fichas modifica el avance del hito, no publica nada.

## ¿Por qué?

Un tablero puede reunir trabajo de varias entregas. Un hito hace visible qué pertenece a una versión concreta.

## ¿Para qué?

Un hito agrupa incidencias y propuestas de un repositorio y muestra cuántas están abiertas o cerradas; no es una versión publicada.

## ¿Cómo?

```text
Tablero: todas las tareas. Hito «Entrega de práctica 0.1»: verificar enlace ✓, agregar ejemplo ☐.
```

Usa un repositorio privado propio de práctica. En **Incidencias (Issues) → Hitos (Milestones)** crea `Entrega de práctica 0.1`, sin fecha. Vincula dos incidencias ficticias: «Verificar el enlace de inicio» y «Agregar un ejemplo». Deja abierta la segunda. Abre el enlace de inicio, anota cómo lo comprobaste y solo entonces cierra la primera. Vuelve al hito.

## ¿Cuándo usarlo?

Cuando puedes nombrar el resultado de una entrega y separar lo indispensable de lo que puede esperar.

**Ponlo a prueba:** Antes de cerrar la primera incidencia, predice qué ficha debe seguir pendiente y qué indicador debería cambiar. Si usas otro ejemplo, justifica cuál tarea puede esperar para la siguiente versión.

## Comprueba el resultado

La vista del hito muestra una incidencia cerrada y una abierta. Puedes nombrar qué falta sin examinar el tablero entero.

## Un paso más

Si una incidencia se retira del alcance, anota por qué y quítala del hito. No la cierres como si se hubiera resuelto ni uses el porcentaje como medida de esfuerzo.

**Referencia:** [documentación oficial](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones).

**Verificación editorial:** flujo revisado con la documentación oficial; no ejecutado en una cuenta.

### Mapa de la idea · Organizar una entrega

Lee el recorrido sin asumir un resultado: Lista de trabajo → Hito → Tareas relacionadas → Criterio de cierre.

~~~mermaid
flowchart LR
 A["Lista de trabajo"] --> B["Hito"] --> C["Tareas relacionadas"] --> D["Criterio de cierre"]
~~~

## Tres retos independientes

Hito 0.1 objetivo portada y enlace, fichas 1 y 2; 0.2 objetivo búsqueda ficha 3. En intermedia 1 y 2 cerradas, 3 abierta por prueba de enlace. En difícil no existe etiqueta publicada.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Clasifica tres fichas en 0.1 y 0.2. **Aceptación:** Agrupa las tres fichas por entregas y justifica la separación por objetivos.

### Intermedia · transfiere

Hito tiene dos cerradas y una abierta; registra qué queda. **Aceptación:** Indica el número de fichas abiertas y cerradas y qué criterio falta completar, sin atribuir una publicación.

### Difícil · decide

Hito 100% sin entrega etiquetada: redacta estado. **Aceptación:** Describe avance del hito y estado de entrega por separado, identificando la referencia que falta validar.

**Diagnóstico:** Si hito 100% y prueba pendiente, revisar criterio y estado.

[Pistas graduales](../practicas/21-pistas-3-0.md) · [Rectifica tu solución](../practicas/21-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Clasifica tareas 8 portada y 9 enlace en 0.1, tarea 10 búsqueda en 0.2 según objetivo.
- 7 días: Hito 0.2: fichas 4–5 cerradas, 6 abierta «probar mapa»; señala progreso y falta.
- 30 días: Hito 100%, etiqueta ausente; explica estado sin afirmar versión publicada.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 21–26](../EVALUACION-ACUMULATIVA.md#tramo-21-26). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 22](22-crea-una-plantilla-para-propuestas-de-cambio.md).
