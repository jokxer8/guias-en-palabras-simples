# Plan Maestro · GitHub desde cero

[← Catálogo](../README.md) · [Índice de la serie](README.md) · [Carpeta de capítulos](capitulos/README.md)

## Empieza aquí

Solo necesitas un navegador para leer. Para practicar, inicia sesión con tu cuenta de GitHub y usa un repositorio privado propio. No necesitas programar, instalar Git ni usar una terminal.

**Objetivo:** Podrás organizar un proyecto, seguir un cambio desde el reporte hasta la entrega y demostrar qué cambió usando el historial.

Sigue 01 → 16. Si llegaste por un tema, consulta «De dónde vienes» antes de hacer su práctica.

## Etapas y señales para avanzar

| Capítulos | Etapa | Señal de que puedes continuar |
|---|---|---|
| 01–04 | Abre tu proyecto y cambia un archivo | Puedes mostrar tu README, un issue y el cambio que lo cerró. |
| 05–06 | Organiza y publica una entrega | El tablero y la etiqueta muestran estados verificables. |
| 07–10 | Aprende a leer herramientas sin depender de ellas | Distingues un paquete, un resultado de Actions y una respuesta documentada. |
| 11–16 | Pasa del reporte a una mejora que se pueda repetir | Puedes reportar, revisar, citar una revisión, revertir, comparar entregas y preparar una plantilla. |
| 17–18 | Resuelve diferencias y revisa antes de fusionar | Puedes distinguir conflicto, diff y comprobaciones automáticas. |
| 19 | Prepara y entrega una contribución | Un reporte de ejemplo se puede repetir. |

## Secuencia publicada · 19 capítulos

| Capítulo | De dónde vienes | Qué debes poder comprobar |
|---|---|---|
| [01 · Crea tu repositorio con un README](capitulos/01-repositorio-y-readme.md) | Ningún capítulo previo. | El repositorio privado `mi-primer-proyecto` muestra el README. |
| [02 · Crea tu primer issue](capitulos/02-primer-issue.md) | [01](capitulos/01-repositorio-y-readme.md) | El issue «Agregar un ejemplo al README» tiene número, criterio de cierre y queda abierto para el 04. |
| [03 · Tu primer commit, sin usar la terminal](capitulos/03-primer-commit.md) | [01](capitulos/01-repositorio-y-readme.md) | `ejemplo.md` aparece en el historial con un mensaje que explica el cambio. |
| [04 · Propón y revisa un cambio con ramas y pull requests](capitulos/04-ramas-y-pull-requests.md) | [02](capitulos/02-primer-issue.md), [03](capitulos/03-primer-commit.md) | Ves el enlace al ejemplo en la rama predeterminada y el issue queda cerrado tras fusionar, si tienes permiso. |
| [05 · Organiza tus tareas con GitHub Projects](capitulos/05-github-projects.md) | [04](capitulos/04-ramas-y-pull-requests.md) | El issue de comprobar las casillas queda cerrado y su tarjeta aparece en «Hecho». |
| [06 · Publica tu primera Release en GitHub](capitulos/06-tu-primera-release.md) | [04](capitulos/04-ramas-y-pull-requests.md), [05](capitulos/05-github-projects.md) | `v0.1.0` abre la revisión esperada y sus notas dicen cómo verificarla. |
| [07 · GitHub Packages: encuentra una versión instalable](capitulos/07-github-packages.md) | [06](capitulos/06-tu-primera-release.md) | Puedes identificar el nombre, una versión y la visibilidad de un paquete sin instalarlo. |
| [08 · GitHub Actions: ejecuta y lee tu primer flujo](capitulos/08-github-actions.md) | [04](capitulos/04-ramas-y-pull-requests.md) | Encuentras el resultado en Summary, o indicas por separado que hiciste solo la lectura. |
| [09 · GitHub Actions: encuentra el primer error](capitulos/09-leer-un-error-en-actions.md) | [08](capitulos/08-github-actions.md) | Identificas la ejecución, el paso que falló y el mensaje que explica el fallo. |
| [10 · GitHub Discussions: comprueba una respuesta marcada](capitulos/10-respuestas-en-discussions.md) | [08](capitulos/08-github-actions.md), [09](capitulos/09-leer-un-error-en-actions.md) | Distingues la respuesta marcada de lo que afirma la documentación. |
| [11 · Reporta un enlace roto con un issue que se pueda comprobar](capitulos/11-reportar-un-enlace-roto.md) | [02](capitulos/02-primer-issue.md), [04](capitulos/04-ramas-y-pull-requests.md) | Otra persona puede repetir el fallo; el issue queda abierto para el 12. |
| [12 · Revisa un pull request: un cambio, una comprobación](capitulos/12-revisar-un-cambio-pequeno.md) | [11](capitulos/11-reportar-un-enlace-roto.md) | La propuesta cambia solo el enlace y el issue queda cerrado al verificar la corrección. |
| [13 · Comparte un enlace que no cambie](capitulos/13-enlace-permanente.md) | [03](capitulos/03-primer-commit.md), [12](capitulos/12-revisar-un-cambio-pequeno.md) | Tienes dos enlaces al mismo archivo y puedes explicar cuál fija una revisión. |
| [14 · Deshaz un cambio sin borrar el historial](capitulos/14-revertir-un-cambio.md) | [04](capitulos/04-ramas-y-pull-requests.md), [12](capitulos/12-revisar-un-cambio-pequeno.md) | El archivo vuelve a su versión anterior y el historial conserva ambos cambios. |
| [15 · Compara dos versiones](capitulos/15-compara-dos-versiones.md) | [06](capitulos/06-tu-primera-release.md), [13](capitulos/13-enlace-permanente.md) | Nombras un archivo añadido, con la etiqueta anterior en base y la nueva en compare. |
| [16 · Crea una plantilla para reportar errores](capitulos/16-plantilla-para-reportar-errores.md) | [04](capitulos/04-ramas-y-pull-requests.md), [11](capitulos/11-reportar-un-enlace-roto.md), [12](capitulos/12-revisar-un-cambio-pequeno.md) | El editor de issues muestra las tres preguntas y cancelas sin publicar un reporte de relleno. |
| [17 · Resuelve tu primer conflicto de edición](capitulos/17-resuelve-un-conflicto.md) | [04: ramas y pull requests](capitulos/04-ramas-y-pull-requests.md) y [14: revertir](capitulos/14-revertir-un-cambio.md) | La propuesta conserva solo la línea acordada. |
| [18 · Qué comprobar antes de fusionar](capitulos/18-comprueba-antes-de-fusionar.md) | [08: GitHub Actions](capitulos/08-github-actions.md), [09: leer un fallo](capitulos/09-leer-un-error-en-actions.md) y [17: resolver un conflicto](capitulos/17-resuelve-un-conflicto.md) | Puedes explicar qué aprobó cada comprobación y qué no se ejecutó. |
| [19 · Prepara instrucciones para colaborar](capitulos/19-prepara-instrucciones-para-colaborar.md) | [16](capitulos/16-plantilla-para-reportar-errores.md) y [18](capitulos/18-comprueba-antes-de-fusionar.md) | La propuesta deja claro cómo reportar, probar y revisar. |

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta serie, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

## Siguiente tramo: todavía no publicado

Los números indican el orden propuesto, no una fecha. Se publican cuando existe una práctica segura y una forma de reconocer el resultado. Si un tema exige algo que aún no está explicado, se prepara primero ese requisito.

| Capítulo previsto | Tema | Base publicada o prevista | Evidencia para darlo por listo |
|---|---|---|---|
| 20 | Proyecto integrador: entrega un cambio de principio a fin | 06, 13, 15, 18 y 19 | Un segundo lector puede seguir el issue, la propuesta, la comprobación y la versión entregada. |

**Prueba de continuidad:** si el lector se pierde al pasar del issue a una rama, del PR a su historial o de la etiqueta a la entrega, se corrige ese paso antes de ampliar la ruta.
