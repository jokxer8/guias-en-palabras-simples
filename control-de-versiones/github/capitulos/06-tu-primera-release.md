# 06 · Publica tu primera Release en GitHub

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-github-projects.md) · [Siguiente →](07-github-packages.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras historial y entrega.

Tag o etiqueta señala commit; Release presenta esa versión y notas; borrador no publicado; adjuntos no prueban validez.

**Predice antes de comprobar:** Predice qué revision debe señalar entrega y cambia descripción antes de guardar borrador.

**Antes de empezar:** Comprueba el ejemplo del README y el estado de la práctica anterior antes de marcar la entrega. Consulta: [04](04-ramas-y-pull-requests.md), [05](05-github-projects.md).

**Meta:** guardar una versión de tu lista de estudio como `v0.1.0` y comprobar qué contiene. **Tiempo estimado:** 10 minutos. Usa tu repositorio privado `mi-primer-proyecto`. Si aún no verificaste el enlace de la portada, hazlo antes de publicar.

## En palabras simples

Las imágenes de los pasos son **maquetas de la interfaz**, con datos de práctica. [Consulta la pantalla o el paso oficial: gestiona Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository).

Un **commit** guarda un cambio. Una **etiqueta** (tag) le da un nombre a un punto exacto del historial. Una **Release** usa esa etiqueta para presentar una versión con notas para quien la va a usar.

![Maqueta: un commit contiene el cambio, la etiqueta v0.1.0 marca ese punto y la Release explica qué cambió.](../../../assets/ruta-primera-release.svg)

Una **etiqueta** identifica el registro que vas a entregar. Las **notas** cuentan qué contiene esa entrega y cómo reconocerla. Si al día siguiente cambias `main`, la entrega que señala la etiqueta anterior sigue siendo la misma.

## 1. Elige qué vas a publicar

- **¿Por qué?** Un repositorio puede tener muchos cambios; una versión debe reunir un resultado que ya comprobaste.
- **¿Para qué?** Para saber qué archivos van a aparecer al abrir esa versión en el futuro.
- **¿Cómo?** En **Code**, selecciona la rama principal. Abre el README y su enlace a `ejemplo.md`. Confirma que ambos son los archivos que quieres compartir. En este ejercicio, escribe `v0.1.0` como nombre de primera versión de práctica.
- **¿Cuándo usarlo?** Cuando tienes un resultado que vale la pena identificar y explicar, no después de cada cambio pequeño.

![Maqueta: Code › Selector de ramas. Revisa en main lo que vas a versionar. Estos archivos deben verse luego en la etiqueta.](../../../assets/interfaz/06-1-preparar-version.svg)

## 2. Prepara la etiqueta y las notas

- **¿Por qué?** Si la rama sigue cambiando, su portada puede mostrar contenido diferente del que publicaste hoy.
- **¿Para qué?** Para señalar la versión exacta y contar qué incluye.
- **¿Cómo?** En la portada del repositorio, abre **Releases → Draft a new release**. En **Choose a tag**, escribe `v0.1.0` y selecciona la opción de crear esa etiqueta si todavía no existe. Si creas la etiqueta ahora, en **Target** elige la rama principal que revisaste. La nueva etiqueta quedará en el último commit de esa rama al publicarla. Si ya existe, seleccionar la etiqueta reutiliza su destino: revísalo antes de continuar. Usa el título `v0.1.0 · Primera lista de estudio` y notas como las de abajo. Mantén el repositorio privado; no necesitas adjuntar archivos ni configurar GitHub Packages.
- **¿Cuándo usarlo?** Cuando quieras que otra persona, o tú más adelante, pueda identificar qué versión está consultando.

![Maqueta: Releases › Draft a new release. Dale un nombre a la versión y revisa el destino. Explica qué incluye en las notas de la Release.](../../../assets/interfaz/06-2-etiqueta-y-notas.svg)

```markdown
## Qué incluye
- Un ejemplo de lista de estudio en la portada.
- Un enlace desde el README a ejemplo.md.

## Cómo comprobarlo
En Code, abre la etiqueta v0.1.0 y sigue el enlace del README a la lista.
```

## 3. Publica y comprueba la versión

- **¿Por qué?** Un borrador no es una versión publicada y las notas no prueban que elegiste el contenido correcto.
- **¿Para qué?** Para confirmar que la Release muestra las notas y que su etiqueta apunta a los archivos esperados.
- **¿Cómo?** Revisa el destino y pulsa **Publish release**. Vuelve a **Releases** para confirmar que aparece `v0.1.0`. En **Code**, abre el selector de ramas y etiquetas, entra en **Tags** y elige `v0.1.0`. En esa vista, confirma que el selector muestra `v0.1.0`, no `main`. Abre el README y sigue su enlace a `ejemplo.md`. La Release queda dentro del repositorio privado: «Publish» no vuelve público el repositorio.
- **¿Cuándo usarlo?** Antes de compartir el enlace a una versión con personas que ya tengan acceso.

![Maqueta: Releases › v0.1.0  +  Code › Tags. Verifica las notas y luego los archivos. Ya no es borrador; la etiqueta abre tu versión.](../../../assets/interfaz/06-3-verificar-release.svg)

**Ponlo a prueba:** Antes de preparar las notas, elige un archivo que alguien debería encontrar en la entrega y una manera de verificarlo. Luego señala qué comprobarías si la nota menciona un archivo que no ves al abrir la etiqueta.

## Comprueba que funcionó

- [ ] La Release tiene la etiqueta `v0.1.0` y el título y las notas esperados.
- [ ] Al navegar por la etiqueta se ven el README y `ejemplo.md`.
- [ ] El enlace abre la lista desde esa versión, no solo desde la rama principal.

**¿La etiqueta ya existe?** Revisa a qué contenido apunta antes de reutilizarla. Si corresponde a una versión anterior, no la muevas para este ejercicio; elige una etiqueta nueva y usa ese mismo nombre en las notas. Si no aparece el botón de publicar, comprueba que tienes acceso de escritura al repositorio.

[GitHub: gestionar Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) · [GitHub: sobre Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)

## Tres retos independientes

Maqueta revisión A corrige enlace de agenda. Para la intermedia A tiene README y B añade manual.md. Para la difícil solo hay constancia de prueba en escritorio, ninguna en móvil.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta notas de v0.1.0 para cambio ficticio. **Aceptación:** Redacta qué se entregaría y la comprobación concreta que respaldaría la nota de versión.

### Intermedia · transfiere

Identifica commit que contiene archivo y etiqueta de borrador. **Aceptación:** Identifica el destino propuesto de la etiqueta y contrasta que el archivo solicitado está en esa revisión.

### Difícil · decide

Notas prometen soporte móvil sin prueba; corrige borrador y justifica. **Aceptación:** Distingue la plataforma probada de la no probada y reformula las notas con un alcance que pueda justificarse.

**Diagnóstico:** Si etiqueta apunta a revisión previa, detén publicación.

[Pistas graduales](../practicas/06-pistas-3-0.md) · [Rectifica tu solución](../practicas/06-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Redacta nota v0.2 para «Corrige enlace a mapa» indicando prueba.
- 7 días: A contiene lista; B agrega manual.md; selecciona revisión que debería recibir etiqueta para incluir manual.
- 30 días: Notas anuncian «probado en móvil» pero solo existe prueba de escritorio. Reescribe la limitación.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 05–06](../EVALUACION-ACUMULATIVA.md#tramo-05-06). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar release, etiqueta, revisión exacta y notas verificables y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](05-github-projects.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 07](07-github-packages.md).
