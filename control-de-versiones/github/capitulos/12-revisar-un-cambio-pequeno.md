# 12 · Revisa un pull request: un cambio, una comprobación

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-reportar-un-enlace-roto.md) · [Siguiente →](13-enlace-permanente.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras reporte, diff y propuesta.

Diff indica líneas añadidas/retiradas; revisión comprueba alcance; cierre de issue requiere criterio, no solo cambio de texto.

**Predice antes de comprobar:** Predice si corregir ruta resuelve el fallo; abre enlace exacto.

**Antes de empezar:** Ten a mano el reporte y reproduce el fallo antes de tocar el enlace. Consulta: [11](11-reportar-un-enlace-roto.md).

**Meta:** corregir el enlace de «Guía rápida» y verificar que la propuesta no toca nada más. Necesitas el issue del capítulo 11 y tu repositorio privado de práctica. **Tiempo estimado:** 12 minutos.

La ficha del capítulo 11 describe el fallo. Tu rama permite cambiar un solo enlace y **Files changed** te deja ver la línea anterior y la nueva. Una diferencia en la pantalla no garantiza que el enlace abra: esa segunda prueba requiere pulsarlo en la rama correcta.

## 1. Propón un cambio con un alcance claro

**¿Por qué?** Si dos fallos se mezclan, cuesta saber cuál se comprobó y qué habría que revertir.

**¿Para qué?** Para que el historial conecte el problema con la edición que lo resolvió.

**¿Cómo?** Crea una rama a partir de la predeterminada, por ejemplo `fix/enlace-guia-rapida`. En el README de esa rama, cambia solo `docs/guia-rapida.md` por `ayuda/guia-rapida.md`. Guarda el cambio con el mensaje «Corrige la ruta de Guía rápida». Abre un **pull request**, una propuesta para incorporar la rama nueva a la predeterminada. En la descripción escribe qué cambió, cómo lo comprobaste y `Closes #N`, sustituyendo `N` por el número real del issue del mismo repositorio. Usado así, GitHub cierra el issue al incorporar el cambio a la rama predeterminada, no al abrir la propuesta.

**¿Cuándo usarlo?** Cuando un issue tiene una solución concreta y quieres revisarla antes de mezclarla con el trabajo principal.

![Maqueta del pull request: se compara fix/enlace-guia-rapida con main y Closes #7 es un ejemplo, no el número del lector.](../../../assets/interfaz/12-1-abrir-pr.svg)

## 2. Lee qué cambió y luego verifica el resultado

**¿Por qué?** El título describe la intención, pero no garantiza que los archivos coincidan con ella.

**¿Para qué?** Para detectar ediciones fuera de alcance y confirmar que el enlace funciona, no solo que cambió de texto.

**¿Cómo?** En **Files changed**, verifica que solo aparece `README.md` y que una línea pasa de `docs/guia-rapida.md` a `ayuda/guia-rapida.md`. Abre el README en la rama de trabajo y pulsa «Guía rápida»: debe abrir el archivo y mostrar su título. Si cambiaste también «Preguntas frecuentes», corrige la rama antes de fusionar. Si está todo bien y tu repositorio de práctica lo permite, fusiona el PR, vuelve al README de la rama predeterminada, abre el enlace y confirma que el issue aparece cerrado. Si una regla impide fusionar, detente y registra el motivo; no desactives la regla.

**¿Cuándo usarlo?** Antes de fusionar cualquier propuesta, incluso una edición de una sola línea. Una revisión propia en un repositorio de práctica no sustituye una aprobación exigida por el equipo.

![Maqueta de Files changed: una línea eliminada y una añadida en el README; etiqueta de comprobación para el enlace de la rama.](../../../assets/interfaz/12-2-diff.svg)

**Ponlo a prueba:** Sin cambiar nada más, predice qué línea saldrá como eliminada y cuál como añadida. Si también cambiara «Preguntas frecuentes», explica qué decisión tomarías antes de fusionar.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** puedes mostrar el issue, el PR y la página que abre el enlace. «Preguntas frecuentes» queda intacto deliberadamente: es una segunda práctica, no un arreglo que deba colarse en este cambio.

</details>

[GitHub Docs: revisar cambios](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request) · [Vincular un PR a un issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

## Tres retos independientes

Diff ficticio: README cambia guia.md (ausente) a docs/guia.md (existente). Para comentar, README línea 8 apunta agenda.md, pero la lista tiene docs/agenda.md. En el difícil hay además dos archivos de estilo modificados no mencionados en el issue.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Revisa propuesta que solo cambia ruta de guía. **Aceptación:** Muestra el fragmento de diff y el resultado de abrir la ruta propuesta, con alcance explícito.

### Intermedia · transfiere

Redacta comentario con hallazgo concreto y prueba repetible. **Aceptación:** Redacta un comentario localizado y un paso de reproducción que permita distinguir la versión anterior de la corrección.

### Difícil · decide

PR arregla enlace e introduce cambios sin relación; decide. **Aceptación:** Clasifica los cambios pertinentes y los ajenos al criterio; explica qué debe resolverse antes de recomendar la integración.

**Diagnóstico:** Si diff incluye modificaciones no relacionadas, detén y separa.

[Pistas graduales](../practicas/12-pistas-3-0.md) · [Rectifica tu solución](../practicas/12-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: PR cambia docs/a.md por docs/b.md; comprueba qué destino existe.
- 7 días: Escribe comentario si la ruta apunta a mapa.md, pero archivo está en docs/mapa.md.
- 30 días: PR corrige enlace y cambia estilo de 5 archivos no solicitados. Decide sin aprobación ficticia.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 11–16](../EVALUACION-ACUMULATIVA.md#tramo-11-16). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 13](13-enlace-permanente.md).
