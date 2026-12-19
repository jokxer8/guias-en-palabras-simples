# 21 · Agrupa trabajo para una entrega con hitos

[Anterior](20-integra-y-demuestra-tu-entrega.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](22-crea-una-plantilla-para-propuestas-de-cambio.md)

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
