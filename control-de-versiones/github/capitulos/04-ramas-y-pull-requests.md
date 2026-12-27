# 04 · Propón y revisa un cambio con ramas y pull requests

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](03-primer-commit.md) · [Siguiente →](05-github-projects.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras issue y commit.

Rama separa cambios; pull request propone integrar origen en destino; base es destino; compare origen; fusión incorpora cambios.

**Predice antes de comprobar:** Predice qué rama muestra cambio antes de fusionar; abre diff.

**Antes de empezar:** Ten a mano el número del issue abierto y el archivo `ejemplo.md`. Consulta: [02](02-primer-issue.md), [03](03-primer-commit.md).

**Meta:** completar «Agregar un ejemplo al README» sin editar primero la versión principal. **Tiempo estimado:** 10–15 minutos. Usa tu repositorio privado `mi-primer-proyecto`, el issue abierto de la guía 02 y `ejemplo.md` de la guía 03.

## En palabras simples

Las imágenes de los pasos son **maquetas de la interfaz**, con datos de práctica. [Consulta la pantalla o el paso oficial: crea un pull request](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

Una **rama** te deja trabajar aparte. Un **pull request** muestra lo que quieres cambiar para que se pueda revisar. **Fusionar** incorpora el cambio revisado a la rama de destino.

![Maqueta: crea una rama, añade el ejemplo al README, revisa el PR y confirma que el issue se cerró.](../../../assets/ruta-ramas-y-pr.svg)

El issue del capítulo 02 describe lo que falta y el commit del 03 registra lo que cambiaste. Ahora el selector **base** indica dónde quieres incorporar el arreglo y **compare** desde dónde se propone. **Files changed** muestra la diferencia para que puedas explicar por qué cambiaría la portada.

## 1. Trabaja en una rama

- **¿Por qué?** Si editas la rama principal directamente, el cambio entra antes de que puedas revisarlo.
- **¿Para qué?** Preparar el cambio aparte sin alterar la versión principal.
- **¿Cómo?** En **Code**, abre el selector de ramas y confirma que estás en la rama predeterminada (normalmente `main`). Escribe `docs/ejemplo-readme` y selecciona **Create branch**. Comprueba que el selector ahora muestra la rama nueva.
- **¿Cuándo usarlo?** Cuando el cambio necesita revisión o quieres probar algo sin alterar la versión de referencia.

![Maqueta: Code › Selector de ramas. Crea la rama a partir de la principal. El selector cambia a docs/ejemplo-readme.](../../../assets/interfaz/04-1-crear-rama.svg)

## 2. Añade el ejemplo al README

- **¿Por qué?** La tarea pide que el ejemplo se pueda entender desde la portada; tener `ejemplo.md` por separado no basta.
- **¿Para qué?** Mostrar un ejemplo breve y enlazar la lista completa.
- **¿Cómo?** En la rama nueva, abre `README.md`, pulsa el lápiz y añade el bloque de abajo. Usa **Preview** y guarda con **Commit changes** en esa rama. Mensaje: `Explicar el ejemplo de lista en el README`.
- **¿Cuándo usarlo?** Cuando un archivo de ejemplo necesita instrucciones o no se encuentra fácilmente desde la portada.

![Maqueta: Code › README.md › Editor. Mira la rama antes de guardar. El ejemplo aparece en tu rama de trabajo.](../../../assets/interfaz/04-2-editar-en-rama.svg)

```markdown
## Ejemplo de lista de estudio

Marca una tarea con [x] cuando la termines. Deja [ ] para las pendientes.

- [ ] Repasar GitHub

[Ir a las actividades de la lista](ejemplo.md#actividades)
```

Antes de guardar, predice qué abrirá cada referencia: `ejemplo.md` abre el archivo; `ejemplo.md#actividades` apunta a una de sus secciones. Revisa que el encabezado de tu archivo guardado siga diciendo «Actividades», como en el [capítulo 03](03-primer-commit.md#comprueba-qué-revisión-tiene-el-destino). Si usaste otro encabezado, copia su enlace real y adapta el fragmento; no cambies el archivo para que coincida por accidente.

## 3. Abre y revisa un pull request (PR)

- **¿Por qué?** Comparar el antes y el después ayuda a descubrir cambios accidentales.
- **¿Para qué?** Revisar la propuesta y vincularla con la tarea que resuelve.
- **¿Cómo?** Ve a **Pull requests → New pull request**. Elige la rama predeterminada como **base** y `docs/ejemplo-readme` como **compare**. Revisa que solo cambie `README.md` y pulsa **Create pull request**. Usa el título `Agregar ejemplo de lista al README` y pon `Closes #1` en la descripción si tu issue es el número 1; usa tu número real. Pulsa **Create pull request** para enviarlo. En el PR abierto usa **Files changed** para volver a comprobar el cambio.
- **¿Cuándo usarlo?** Cuando quieras evaluar una propuesta antes de incorporarla al trabajo principal.

![Maqueta: Pull requests › New pull request. Base recibe el cambio; compare lo propone. Comprueba que solo cambió README.md.](../../../assets/interfaz/04-3-comparar-pr.svg)

## 4. Fusiona y confirma el cierre

- **¿Por qué?** Una propuesta abierta todavía no es el resultado en la rama principal.
- **¿Para qué?** Incorporar el cambio revisado y confirmar que resolvió la tarea.
- **¿Cómo?** Antes de fusionar, comprueba que el issue vinculado sigue abierto. Si el cambio está bien, en tu repositorio de práctica usa **Merge pull request** y confirma. Abre **Code** en la rama predeterminada, sigue el enlace a la sección «Actividades» de `ejemplo.md` y vuelve a **Issues** para verificar el cierre.
- **¿Cuándo usarlo?** Cuando la propuesta cumple lo acordado. En un proyecto compartido, respeta los permisos y revisiones requeridos.

![Maqueta: Pull requests › Conversación. Comprueba el PR y luego el issue. El enlace de main abre ejemplo.md.](../../../assets/interfaz/04-4-fusionar-pr.svg)

**Ponlo a prueba:** Antes de fusionar, explica dónde se verá el ejemplo y dónde todavía no. Predice qué pasaría con el issue si cierras el pull request sin fusionarlo.

## Comprueba que funcionó

- [ ] El PR dice **Merged** y en **Files changed** solo aparece el README.
- [ ] En la rama predeterminada se ve el ejemplo y el enlace abre `ejemplo.md` en el encabezado previsto; comprueba ambas cosas.
- [ ] El issue correcto dice **Closed**.

**¿Sigue abierto?** Revisa que `Closes #` lleva el número real, sin espacio entre `#` y el número, que lo escribiste en la descripción y que el PR se fusionó a la rama predeterminada. Cerrar un PR sin fusionarlo no completa el ejercicio.

[GitHub: crear un pull request](https://docs.github.com/es/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request) · [GitHub: vincularlo a un issue](https://docs.github.com/es/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

## Tres retos independientes

En la maqueta base main, rama horario propone «Lunes 9:00». Issue 2: README contiene un enlace `agenda.md#turno`, pero `agenda.md` no existe; `docs/agenda.md` sí contiene «## Turnos de estudio» y «## Turnos de trabajo». PR 4 propone mover la ruta al archivo existente y el issue pide llegar al encabezado «Turnos de estudio». Comprueba tanto la ruta como la sección. En el difícil, el formulario muestra base ensayo y compare main, pero se quiere entregar a main.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Describe propuesta para agregar horario ficticio. **Aceptación:** Representa base y origen y redacta un título que delimite el cambio ficticio.

### Intermedia · transfiere

Relaciona el issue 2 con la propuesta 4. Determina el enlace completo y dibuja la revisión antes/después sin cambiar el manual. **Aceptación:** Asocia ambas fichas; compara la única línea del README que cambiará y demuestra por qué un enlace al archivo correcto que lleve al otro encabezado no cumple.

### Difícil · decide

Propuesta apunta en sentido contrario; explica corrección sin publicar. **Aceptación:** Identifica el sentido incorrecto de la propuesta y los controles que deben revisarse antes de integrarla.

**Diagnóstico:** Si destino no es el previsto, no fusiones: revisa base/compare.

[Pistas graduales](../practicas/04-pistas-3-0.md) · [Rectifica tu solución](../practicas/04-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Dibuja PR ensayo→main que agrega Sala 2, incluyendo los dos nombres.
- 7 días: Issue 4 pide corregir docs/notas.md; liga propuesta 9 y comprueba destino en maqueta.
- 30 días: PR muestra base ensayo y compare main cuando se quiere entregar a main. Corrige dirección en papel y explica qué evidencia cambia.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 01–04](../EVALUACION-ACUMULATIVA.md#tramo-01-04). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar rama de origen, base, pr y prueba de cambio y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](01-repositorio-y-readme.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 05](05-github-projects.md).
