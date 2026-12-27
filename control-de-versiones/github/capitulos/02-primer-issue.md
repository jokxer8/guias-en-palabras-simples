# 02 · Crea tu primer issue

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-repositorio-y-readme.md) · [Siguiente →](03-primer-commit.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras README y repositorio privado.

Issue es ficha numerada para problema o tarea; título describe propósito; criterio de cierre dice cómo verificar; estado abierto no significa en curso.

**Predice antes de comprobar:** Predice si una ficha con solo «arreglar» permite verificar cierre; reescribe.

**Antes de empezar:** Usa el repositorio privado del capítulo 01. Consulta: [01](01-repositorio-y-readme.md).

**Meta:** registrar una mejora para tu propio proyecto y saber cuándo cerrarla. **Tiempo estimado:** 5 minutos.

## En palabras simples

Las imágenes de los pasos son **maquetas de la interfaz**, con datos de práctica. GitHub Docs explica cómo [crear](https://docs.github.com/es/issues/tracking-your-work-with-issues/using-issues/creating-an-issue) y [cerrar](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/closing-an-issue) un issue.

Un **issue** es una ficha para seguir una tarea, un error o una mejora. Si el repositorio es el cuaderno del proyecto, un issue es la nota que dice **qué falta hacer**. Crear la ficha no cambia los archivos.

![Maqueta de un issue abierto con el título Agregar un ejemplo al README, número 1 y criterio de cierre.](../../../assets/ejemplo-issue.svg)

Antes de registrar una incidencia con un enlace, repasa [archivo y sección en el capítulo 01](01-repositorio-y-readme.md#cómo-llegar-a-otro-archivo-o-a-una-sección). Supón que en la maqueta existe `docs/guia.md`, con las secciones «Mapa» y «Uso». Desde el README hay dos referencias: `docs/guia.md#uso` y `docs/otra-guia.md` (este segundo archivo no existe). Predice qué parte falla en cada una. Después, imagina que una tercera referencia abre `docs/guia.md#mapas`. El archivo existe, pero el fragmento no coincide con ningún encabezado. Si solo compruebas que abre el archivo, puedes confundir ese caso con un éxito.

Para reproducirlo, anota ruta, fragmento (si existe), rama seleccionada, resultado observado y encabezado esperado. En la maqueta puedes contrastar esos datos en la lista de archivos y títulos; con acceso a tu repositorio, abre primero el archivo, luego pulsa el enlace de la portada y comprueba a qué encabezado llega. No atribuyas el fallo a los permisos si solo conoces el texto del enlace.

Un criterio de cierre es una prueba que puedes expresar sin depender de quién haga el trabajo. «Que quede bonito» no da esa prueba. «Que desde la portada se pueda abrir el ejemplo y leer cómo usarlo» sí permite comprobar el resultado.

## 1. Crear una ficha de trabajo (issue)

- **¿Por qué?** Una tarea que queda solo en una conversación es fácil de olvidar o interpretar de otra manera.
- **¿Para qué?** Para dejar en un solo lugar qué falta y cómo sabrás que está listo.
- **¿Cómo?** En tu repositorio de práctica, abre **Issues → New issue**. Si ves plantillas, elige una de tarea o el formulario en blanco. Usa el título **Agregar un ejemplo al README** y escribe: «El README no muestra un ejemplo. Está listo cuando incluya un ejemplo y explique cómo usarlo». Pulsa **Create** o el botón de envío.
- **¿Cuándo usarlo?** Cuando descubras un error, quieras proponer una mejora o necesites anotar una tarea que no resolverás ahora.

![Maqueta: Issues › New issue. Pon el resultado esperado en la descripción. La ficha nueva muestra un número y Open.](../../../assets/interfaz/02-1-crear-issue.svg)

## 2. Decidir cuándo cerrar un issue

- **¿Por qué?** Si cierras la ficha antes de tiempo, la tarea deja de aparecer entre las pendientes.
- **¿Para qué?** Para que quede claro que se cumplió lo que pedía la ficha, y dónde se puede ver.
- **¿Cómo?** Lee el criterio de la ficha. Cuando el ejemplo y las instrucciones estén en el README, añade un comentario que indique dónde quedaron y pulsa **Close issue**. Para seguir la serie, no lo cierres aquí: en la guía 04 verás cómo se cierra al incorporar el cambio.
- **¿Cuándo usarlo?** Cierra el issue después de comprobar que el trabajo cumple su criterio. Si aún falta algo, déjalo abierto.

![Maqueta: Issues › Ficha de trabajo. Busca el botón al pie de la conversación. En esta práctica déjalo Open hasta la guía 04.](../../../assets/interfaz/02-2-cerrar-issue.svg)

**Ponlo a prueba:** Redacta otra ficha para un proyecto inventado y explica qué observarías para cerrarla. Puedes redactarla en una nota: no hace falta abrir otro issue.

## Comprueba que funcionó

Vuelve a **Issues**. La ficha debe aparecer abierta, con un número como `#1`. Ábrela y revisa que otra persona pueda entender qué hacer y cómo comprobar que quedó listo.

**¿No aparece Issues?** Revisa que la función esté habilitada en el repositorio de práctica. No abras tareas ficticias en repositorios de otras personas. En un repositorio público, tampoco pongas datos privados o secretos en la ficha.

## Tres retos independientes

Para el reto fácil, revisión A: README enlaza agenda.md, que no existe. El segundo reporte pide añadir dos ejemplos; no describe el mismo fallo.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta tarea para corregir enlace a agenda. **Aceptación:** Escribe título, situación que se quiere corregir y criterio explícito que permita comprobarla.

### Intermedia · transfiere

Distingue dos reportes, uno para enlace roto y otro para agregar ejemplos. **Aceptación:** Formula dos fichas diferenciadas con objetivo y criterio de cierre propio, sin confundir los alcances.

### Difícil · decide

Recibes «no funciona». Escribe preguntas y criterio sin afirmar causa. **Aceptación:** Presenta preguntas para obtener el contexto faltante y un criterio de reproducción, sin atribuir una causa sin comprobar.

**Diagnóstico:** Si ya hay una ficha del mismo problema, revisa antes de duplicarla.

[Pistas graduales](../practicas/02-pistas-3-0.md) · [Rectifica tu solución](../practicas/02-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Redacta issue para enlace ficticio a normas.md que devuelve «no encontrado».
- 7 días: Clasifica issue 5 para enlace roto e issue 6 para nueva sección de ejemplos; redacta criterios distintos.
- 30 días: Un reporte dice «No abre» al acceder a docs/guia.md, versión A; formula preguntas y una prueba sin inventar causa.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 01–04](../EVALUACION-ACUMULATIVA.md#tramo-01-04). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 03](03-primer-commit.md).
