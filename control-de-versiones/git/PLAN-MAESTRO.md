# Plan Maestro · Git desde cero

[← Guía](README.md) · [Capítulos](capitulos/README.md)

| Tramo | Qué aprenderás | Cómo lo compruebas |
|---|---|---|
| 01–03 · Historial local | Primer registro, diferencias y archivos que Git debe ignorar. | Distingues lo modificado, lo preparado y lo registrado. |
| 04–06 · Cambios en paralelo | Ramas, fusión y corrección sin borrar el historial. | Compruebas en qué rama estás y qué cambio quedó registrado. |
| 07–10 · De tu equipo a GitHub | Remoto privado, sincronización, resolución de conflictos y entrega. | Identificas el mismo commit en Git local y en GitHub. |

[Preparación auxiliar](PREPARA-TU-ENTORNO.md) antes del capítulo 01, sin sumar capítulos.

Cada tema responde **¿Por qué?**, **¿Para qué?**, **¿Cómo?** y **¿Cuándo usarlo?**, con un gráfico propio y una práctica comprobable. No practiques con archivos reales, secretos ni repositorios ajenos.

## Recorrido capítulo a capítulo

La tabla combina capítulos disponibles y próximos capítulos en el orden de aprendizaje. **Pendiente** significa planificado, sin archivo ni fecha comprometida; **Publicado** significa que el capítulo está accesible, no que el lector ya hizo la práctica.

| Capítulo | Aprende antes | Qué puedes comprobar | Estado |
|---|---|---|---|
| [01 · Tu primer historial local](capitulos/01-primer-historial-local.md) | Ninguno | Registras una primera versión de la lista. | Publicado |
| [02 · Compara antes de registrar un cambio](capitulos/02-compara-tus-cambios.md) | 01 | Distingues el archivo editado de los cambios preparados. | Publicado |
| [03 · Ignora archivos generados sin perderlos](capitulos/03-ignora-archivos-generados.md) | 02 | Compruebas que el informe queda en disco y fuera del historial. | Publicado |
| [04 · Crea una rama para probar una idea](capitulos/04-crea-una-rama-local.md) | 03 | Compruebas que el cambio está en la rama de trabajo, no en la base. | Publicado |
| [05 · Integra una rama y comprueba qué llegó](capitulos/05-integra-una-rama-y-comprueba-que-llego.md) | 04 | Fusionas una rama de práctica y verificas el contenido y la rama de destino sin perder el historial. | Publicado |
| [06 · Revierte un cambio ya registrado](capitulos/06-revierte-un-cambio-ya-registrado.md) | 05 | El contenido vuelve al estado esperado y aparece un registro nuevo que explica la reversión. | Publicado |
| [07 · Conecta tu repositorio local con un remoto privado](capitulos/07-conecta-tu-repositorio-con-un-remoto-privado.md) | 01–06; GitHub 01 como lectura opcional | Identificas origen y destino; compruebas qué rama y qué registro subiste al repositorio de práctica. | Publicado |
| [08 · Trae cambios remotos sin integrarlos a ciegas](capitulos/08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md) | 07 | Distingues descargar cambios de incorporarlos y sincronizas un cambio ensayado solo si no hay divergencias. | Publicado |
| [09 · Resuelve un conflicto de texto en dos ramas locales](capitulos/09-resuelve-un-conflicto-de-texto.md) | 05 y 08 | Explicas por qué hubo conflicto y verificas que el archivo final conserva el texto acordado. | Publicado |
| [10 · Proyecto: entrega y recupera una versión de tu lista](capitulos/10-entrega-y-recupera-una-version.md) | 06–09 | Etiquetas una versión de práctica, muestras sus diferencias y demuestras qué cambio se revierte sin borrar el historial. | Publicado |
| [11 · Prácticas fáciles: reconoce qué guardó Git](capitulos/11-practicas-faciles-reconoce-que-guardo-git.md) | 01–10 · Ruta base | Con ejercicios cortos, distingues archivos cambiados, preparados e ignorados, y lees historial, ramas, etiquetas y estado del remoto de práctica sin tocar proyectos reales. | Publicado |
| [12 · Prácticas intermedias: ordena cambios que llegaron por separado](capitulos/12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado.md) | 11 | En una lista nueva, reconcilias dos cambios, conservas el historial y justificas con una comparación qué versión llegó al remoto de práctica. | Publicado |
| [13 · Prácticas difíciles: recupera y entrega una revisión](capitulos/13-practicas-dificiles-recupera-y-entrega-una-revision.md) | 12 | Resuelves un conflicto preparado, recuperas una corrección y dejas una entrega con etiqueta y evidencia reproducible sin reescribir el historial. | Publicado |

**Cierre práctico · 11–13.** Estos son los últimos capítulos de la ruta. Cada nivel presenta problemas distintos y trae dos documentos separados: **Pistas** y **Rectifica tu solución**. Los enunciados incluyen el resultado que se espera, pero no los pasos de la solución. Intenta resolver primero el ejercicio, consulta las pistas solo si te hacen falta y luego compara tu evidencia con la solución explicada. [Formato de las prácticas](../../PLAN-MAESTRO.md#cierre-práctico-de-cada-guía).

**Fuentes:** [tutorial oficial de Git](https://git-scm.com/docs/gittutorial) y, como apoyo complementario, [Git Notes for Professionals](https://goalkicker.com/GitBook/) (GoalKicker y colaboradores de Stack Overflow Documentation).

## Evaluación acumulativa 3.2

Al terminar cada tramo utiliza la [evaluación acumulativa](EVALUACION-ACUMULATIVA.md). Los nuevos retos de cada capítulo incluyen ayuda gradual y rectificación separadas. La secuencia y total de capítulos se mantienen; publicación, ejecución técnica y validación pedagógica son estados distintos.


## Recorrido de comprobación 3.2

Completa el encargo al cerrar cada módulo. Si no puedes resolverlo sin ayuda, vuelve al capítulo correspondiente e intenta el caso alternativo. No se bloquea el acceso a capítulos posteriores.

- [01–03 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-01-03); [inicio del tramo](capitulos/01-primer-historial-local.md).
- [04–06 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-04-06); [inicio del tramo](capitulos/04-crea-una-rama-local.md).
- [07–10 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-07-10); [inicio del tramo](capitulos/07-conecta-tu-repositorio-con-un-remoto-privado.md).

[Matriz de conocimientos](MATRIZ-CONOCIMIENTOS.md) · [Rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

## Contraprueba de selección

El repaso de 30 días del capítulo 02 ahora define el estado inicial y el orden de ediciones. El [verificador local](practicas/verificar_seleccion_3_2.py) registró únicamente la edición autorizada y detectó la variante que vuelve a preparar el archivo completo; se ejecutó con Git local en carpetas temporales. No hubo prueba en dispositivos ajenos.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
