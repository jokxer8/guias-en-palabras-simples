# Plan Maestro · GitHub desde cero

[← Catálogo](../../README.md) · [Índice de la serie](README.md) · [Carpeta de capítulos](capitulos/README.md)

## Empieza aquí

Solo necesitas un navegador para leer. Para practicar, inicia sesión con tu cuenta de GitHub y usa un repositorio privado propio. No necesitas programar, instalar Git ni usar una terminal.

**Objetivo:** Podrás organizar un proyecto, seguir un cambio desde el reporte hasta la entrega y demostrar qué cambió usando el historial.

Sigue 01 → 29. Si llegaste por un tema, consulta «De dónde vienes» antes de hacer su práctica.

## Etapas y señales para avanzar

| Capítulos | Etapa | Señal de que puedes continuar |
|---|---|---|
| 01–04 | Abre tu proyecto y cambia un archivo | Puedes mostrar tu README, distinguir ruta de fragmento, reproducir un enlace roto y demostrar el cambio que lo corrige. |
| 05–06 | Organiza y publica una entrega | El tablero y la etiqueta muestran estados verificables. |
| 07–10 | Aprende a leer herramientas sin depender de ellas | Distingues un paquete, un resultado de Actions y una respuesta documentada. |
| 11–16 | Pasa del reporte a una mejora que se pueda repetir | Puedes reportar, revisar, citar una revisión, revertir, comparar entregas y preparar una plantilla. |
| 17–18 | Resuelve diferencias y revisa antes de fusionar | Puedes distinguir conflicto, diff y comprobaciones automáticas. |
| 19–20 | Prepara y entrega una contribución | Demuestras qué cambió, en cuál revisión y con qué prueba. |
| 21–26 | Planifica y mantén una entrega | Pasas del hito y la revisión a una versión de mantenimiento con pruebas. |

## Recorrido capítulo a capítulo

La tabla combina capítulos disponibles y próximos capítulos en el orden de aprendizaje. **Pendiente** significa planificado, sin archivo ni fecha comprometida; **Publicado** significa que el capítulo está accesible, no que el lector ya hizo la práctica.

| Capítulo | De dónde vienes | Qué debes poder comprobar | Estado |
|---|---|---|---|
| [01 · Crea tu repositorio con un README](capitulos/01-repositorio-y-readme.md) | Ningún capítulo previo. | El repositorio privado `mi-primer-proyecto` muestra el README. | Publicado |
| [02 · Crea tu primer issue](capitulos/02-primer-issue.md) | [01](capitulos/01-repositorio-y-readme.md) | El issue «Agregar un ejemplo al README» tiene número, criterio de cierre y queda abierto para el 04. | Publicado |
| [03 · Tu primer commit, sin usar la terminal](capitulos/03-primer-commit.md) | [01](capitulos/01-repositorio-y-readme.md) | `ejemplo.md` aparece en el historial con un mensaje que explica el cambio. | Publicado |
| [04 · Propón y revisa un cambio con ramas y pull requests](capitulos/04-ramas-y-pull-requests.md) | [02](capitulos/02-primer-issue.md), [03](capitulos/03-primer-commit.md) | Ves el enlace al ejemplo en la rama predeterminada y el issue queda cerrado tras fusionar, si tienes permiso. | Publicado |
| [05 · Organiza tus tareas con GitHub Projects](capitulos/05-github-projects.md) | [04](capitulos/04-ramas-y-pull-requests.md) | El issue de comprobar las casillas queda cerrado y su tarjeta aparece en «Hecho». | Publicado |
| [06 · Publica tu primera Release en GitHub](capitulos/06-tu-primera-release.md) | [04](capitulos/04-ramas-y-pull-requests.md), [05](capitulos/05-github-projects.md) | `v0.1.0` abre la revisión esperada y sus notas dicen cómo verificarla. | Publicado |
| [07 · GitHub Packages: encuentra una versión instalable](capitulos/07-github-packages.md) | [06](capitulos/06-tu-primera-release.md) | Puedes identificar el nombre, una versión y la visibilidad de un paquete sin instalarlo. | Publicado |
| [08 · GitHub Actions: ejecuta y lee tu primer flujo](capitulos/08-github-actions.md) | [04](capitulos/04-ramas-y-pull-requests.md) | Encuentras el resultado en Summary, o indicas por separado que hiciste solo la lectura. | Publicado |
| [09 · GitHub Actions: encuentra el primer error](capitulos/09-leer-un-error-en-actions.md) | [08](capitulos/08-github-actions.md) | Identificas la ejecución, el paso que falló y el mensaje que explica el fallo. | Publicado |
| [10 · GitHub Discussions: comprueba una respuesta marcada](capitulos/10-respuestas-en-discussions.md) | [08](capitulos/08-github-actions.md), [09](capitulos/09-leer-un-error-en-actions.md) | Distingues la respuesta marcada de lo que afirma la documentación. | Publicado |
| [11 · Reporta un enlace roto con un issue que se pueda comprobar](capitulos/11-reportar-un-enlace-roto.md) | [02](capitulos/02-primer-issue.md), [04](capitulos/04-ramas-y-pull-requests.md) | Otra persona puede repetir el fallo; el issue queda abierto para el 12. | Publicado |
| [12 · Revisa un pull request: un cambio, una comprobación](capitulos/12-revisar-un-cambio-pequeno.md) | [11](capitulos/11-reportar-un-enlace-roto.md) | La propuesta cambia solo el enlace y el issue queda cerrado al verificar la corrección. | Publicado |
| [13 · Comparte un enlace que no cambie](capitulos/13-enlace-permanente.md) | [03](capitulos/03-primer-commit.md), [12](capitulos/12-revisar-un-cambio-pequeno.md) | Tienes dos enlaces al mismo archivo y puedes explicar cuál fija una revisión. | Publicado |
| [14 · Deshaz un cambio sin borrar el historial](capitulos/14-revertir-un-cambio.md) | [04](capitulos/04-ramas-y-pull-requests.md), [12](capitulos/12-revisar-un-cambio-pequeno.md) | El archivo vuelve a su versión anterior y el historial conserva ambos cambios. | Publicado |
| [15 · Compara dos versiones](capitulos/15-compara-dos-versiones.md) | [06](capitulos/06-tu-primera-release.md), [13](capitulos/13-enlace-permanente.md) | Nombras un archivo añadido, con la etiqueta anterior en base y la nueva en compare. | Publicado |
| [16 · Crea una plantilla para reportar errores](capitulos/16-plantilla-para-reportar-errores.md) | [04](capitulos/04-ramas-y-pull-requests.md), [11](capitulos/11-reportar-un-enlace-roto.md), [12](capitulos/12-revisar-un-cambio-pequeno.md) | El editor de issues muestra las tres preguntas y cancelas sin publicar un reporte de relleno. | Publicado |
| [17 · Resuelve tu primer conflicto de edición](capitulos/17-resuelve-un-conflicto.md) | [04: ramas y pull requests](capitulos/04-ramas-y-pull-requests.md) y [14: revertir](capitulos/14-revertir-un-cambio.md) | La propuesta conserva solo la línea acordada. | Publicado |
| [18 · Qué comprobar antes de fusionar](capitulos/18-comprueba-antes-de-fusionar.md) | [08: GitHub Actions](capitulos/08-github-actions.md), [09: leer un fallo](capitulos/09-leer-un-error-en-actions.md) y [17: resolver un conflicto](capitulos/17-resuelve-un-conflicto.md) | Puedes explicar qué aprobó cada comprobación y qué no se ejecutó. | Publicado |
| [19 · Prepara instrucciones para colaborar](capitulos/19-prepara-instrucciones-para-colaborar.md) | [16](capitulos/16-plantilla-para-reportar-errores.md) y [18](capitulos/18-comprueba-antes-de-fusionar.md) | La propuesta deja claro cómo reportar, probar y revisar. | Publicado |
| [20 · Integra lo aprendido en una entrega verificable](capitulos/20-integra-y-demuestra-tu-entrega.md) | [13](capitulos/13-enlace-permanente.md), [18](capitulos/18-comprueba-antes-de-fusionar.md) y [19](capitulos/19-prepara-instrucciones-para-colaborar.md) | El informe enlaza el issue, la propuesta y la revisión con la prueba manual. | Publicado |
| [21 · Agrupa trabajo para una entrega con hitos](capitulos/21-agrupa-trabajo-para-una-entrega-con-hitos.md) | 05, 06 y 20 | Distingues el tablero del hito y compruebas qué tarea falta para una versión de práctica. | Publicado |
| [22 · Crea una plantilla para propuestas de cambio](capitulos/22-crea-una-plantilla-para-propuestas-de-cambio.md) | 16, 19 y 21 | Una propuesta nueva muestra espacios para el motivo, la prueba y el vínculo al reporte. | Publicado |
| [23 · Revisa una línea y responde con un cambio comprobable](capitulos/23-revisa-una-linea-y-responde-con-un-cambio-comprobable.md) | 12, 18 y 22 | Localizas una observación en el diff y muestras la corrección sin simular la aprobación de otra persona. | Publicado |
| [24 · Comprueba documentación al abrir una propuesta](capitulos/24-comprueba-documentacion-al-abrir-una-propuesta.md) | 08, 09 y 23 | Una comprobación de ejemplo pasa y otra falla en datos ficticios; identificas su alcance y mantienes permisos mínimos. | Publicado |
| [25 · Escribe notas de versión que se puedan comprobar](capitulos/25-escribe-notas-de-version-verificables.md) | 06, 15, 21 y 24 | Relacionas el hito, los cambios y sus pruebas con una versión sin prometer más de lo que comprobaste. | Publicado |
| [26 · Proyecto: mantén una entrega después de publicarla](capitulos/26-manten-una-entrega-despues-de-publicarla.md) | 22–25 | Recorres un reporte, su arreglo y una entrega de mantenimiento con pruebas y enlaces verificables. | Publicado |
| [27 · Prácticas fáciles: sigue el rastro de un cambio](capitulos/27-practicas-faciles-sigue-el-rastro-de-un-cambio.md) | 01–26 · Ruta base | En un repositorio de ejemplo, ubicas README, issue, propuesta, proyecto e hito, y distingues revisión, versión, paquete y registros de comprobación. | Publicado |
| [28 · Prácticas intermedias: prepara una contribución revisable](capitulos/28-practicas-intermedias-prepara-una-contribucion-revisable.md) | 27 | En un repositorio privado nuevo organizas reportes y tareas, usas una plantilla, manejas una observación y eliges qué comprobación resuelve la duda. | Publicado |
| [29 · Prácticas difíciles: entrega y corrige una versión](capitulos/29-practicas-dificiles-entrega-y-corrige-una-version.md) | 28 | Ejecutas una entrega ficticia con una comprobación fallida preparada; documentas la corrección, las notas de versión y las pruebas que respaldan su publicación privada. | Publicado |

**Cierre práctico · 27–29.** Estos son los últimos capítulos de la ruta. Cada nivel presenta problemas distintos y trae dos documentos separados: **Pistas** y **Rectifica tu solución**. Los enunciados incluyen el resultado que se espera, pero no los pasos de la solución. Intenta resolver primero el ejercicio, consulta las pistas solo si te hacen falta y luego compara tu evidencia con la solución explicada. [Formato de las prácticas](../../PLAN-MAESTRO.md#cierre-práctico-de-cada-guía).

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta serie, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

## Verifica la ruta con un lector nuevo

**Prueba de continuidad:** si el lector se pierde al pasar del issue a una rama, del PR a su historial o de la etiqueta a la entrega, se corrige ese paso antes de ampliar la ruta.

## Evaluación acumulativa 3.2

Al terminar cada tramo utiliza la [evaluación acumulativa](EVALUACION-ACUMULATIVA.md). Los nuevos retos de cada capítulo incluyen ayuda gradual y rectificación separadas. La secuencia y total de capítulos se mantienen; publicación, ejecución técnica y validación pedagógica son estados distintos.


## Recorrido de comprobación 3.2

Completa el encargo al cerrar cada módulo. Si no puedes resolverlo sin ayuda, vuelve al capítulo correspondiente e intenta el caso alternativo. No se bloquea el acceso a capítulos posteriores.

- [01–04 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-01-04); [inicio del tramo](capitulos/01-repositorio-y-readme.md).
- [05–06 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-05-06); [inicio del tramo](capitulos/05-github-projects.md).
- [07–10 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-07-10); [inicio del tramo](capitulos/07-github-packages.md).
- [11–16 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-11-16); [inicio del tramo](capitulos/11-reportar-un-enlace-roto.md).
- [17–18 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-17-18); [inicio del tramo](capitulos/17-resuelve-un-conflicto.md).
- [19–20 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-19-20); [inicio del tramo](capitulos/19-prepara-instrucciones-para-colaborar.md).
- [21–26 · evaluación](EVALUACION-ACUMULATIVA.md#tramo-21-26); [inicio del tramo](capitulos/21-agrupa-trabajo-para-una-entrega-con-hitos.md).

[Matriz de conocimientos](MATRIZ-CONOCIMIENTOS.md) · [Rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

## Contraprueba de la tercera auditoría

El primer módulo enseña rutas y anclas antes del issue y la propuesta; cada tramo enlaza a su rectificación concreta. El [verificador de navegación](practicas/verificar_navegacion_3_2.py) comprobó 13 módulos de Git, GitHub y Algoritmia y ejecutó el modelo de enlace en repositorio Git local desechable. El contraste de secciones es una reproducción de la regla de encabezados sencillos, no certifica renderización de GitHub ni aprendizaje.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
