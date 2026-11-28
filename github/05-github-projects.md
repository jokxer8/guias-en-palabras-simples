# 05 · Organiza tus tareas con GitHub Projects

[← Índice](README.md) · [Anterior: ramas y pull requests](04-ramas-y-pull-requests.md) · [Siguiente: tu primera Release →](06-tu-primera-release.md)

**Meta:** organizar una tarea real de tu repositorio privado `mi-primer-proyecto` y comprobar en el tablero y en el issue que terminó. **Tiempo estimado:** 10–15 minutos. Partimos del README y de `ejemplo.md` de la guía anterior.

## En palabras simples

Las imágenes de los pasos son **maquetas de la interfaz**, con datos de práctica. [Consulta la pantalla o el paso oficial: crea un Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project).

El **issue** dice qué hay que hacer y guarda la conversación. El **tablero** muestra en qué etapa va esa misma tarea. Agregar un issue al tablero no crea una copia.

![Maqueta del tablero: una tarjeta pasa de Por hacer a En progreso y luego a Hecho. El número del issue no cambia.](../assets/tablero-projects.svg)

## 1. Crea un tablero privado

- **¿Por qué?** Una lista de issues no siempre deja claro qué empezaste y qué sigue pendiente.
- **¿Para qué?** Para ver tus tareas agrupadas por etapa.
- **¿Cómo?** Abre tu perfil de GitHub y entra en **Projects → New project**. Elige **Board**, escribe `Mi lista de estudio` como nombre y pulsa **Create project**. No importes todo el repositorio para este ejercicio. En la configuración del proyecto verifica que la visibilidad sea **Private**. Busca las columnas **Todo**, **In progress** y **Done** (Por hacer, En progreso y Hecho).
- **¿Cuándo usarlo?** Cuando tienes varias tareas o necesitas coordinar qué se está haciendo. Un solo issue puede bastar para una tarea suelta.

![Maqueta: Tu perfil › Projects › New project. Empieza con la vista Board. Busca Todo, In progress y Done.](../assets/interfaz/05-1-crear-tablero.svg)

## 2. Agrega una tarea sin duplicarla

- **¿Por qué?** Dos issues para el mismo trabajo separan el contexto y dificultan saber cuál cerrar.
- **¿Para qué?** Para ver en el tablero el mismo issue que vive en el repositorio.
- **¿Cómo?** En el repositorio de práctica, registra `Comprobar el enlace a la lista de estudio` si esa comprobación está pendiente. Escribe: «Desde el README de la rama principal, el enlace “Ver la lista completa” abre ejemplo.md». Si ya tienes un issue abierto para esa tarea, usa ese. Copia su URL, vuelve al tablero y usa **+ Add item** en **Todo**. Pega la URL y elige el issue encontrado. No elijas crear un borrador. Opcional: agrega del mismo modo el issue cerrado «Agregar un ejemplo al README» en **Done** para ver la diferencia.
- **¿Cuándo usarlo?** Cuando el trabajo ya está registrado y quieres incluirlo en tu planificación.

![Maqueta: Projects › Tablero › Todo. Pega la URL y elige el issue encontrado. Al abrir la tarjeta ves el mismo issue.](../assets/interfaz/05-2-agregar-issue.svg)

## 3. Mueve la tarjeta y comprueba el cierre

- **¿Por qué?** El campo **Status** del tablero y el estado **Open/Closed** del issue pueden cambiar juntos o por separado, según la configuración.
- **¿Para qué?** Para que el tablero indique el progreso sin dar por terminada una tarea que no comprobaste.
- **¿Cómo?** Mueve la tarjeta a **In progress** al empezar. Si no puedes arrastrarla, abre la tarjeta y cambia el campo **Status**. Desde el README de la rama principal, sigue el enlace a `ejemplo.md`. Si abre el archivo esperado, vuelve al issue y ciérralo si sigue abierto. Comprueba si el tablero lo movió a **Done**; si no, ajusta el campo manualmente. Si el enlace falla, deja el issue abierto y anota lo que encontraste.
- **¿Cuándo usarlo?** Cada vez que empieces una tarea o confirmes que cumple su criterio de cierre.

![Maqueta: Projects › Done  +  Issues › Ficha. Mira las dos pantallas después de verificar. No uses solo la columna para darlo por cerrado.](../assets/interfaz/05-3-verificar-cierre.svg)

## Comprueba que funcionó

- [ ] La tarjeta abre el issue original, con el mismo número y URL.
- [ ] El enlace de la portada abre `ejemplo.md` desde la rama principal.
- [ ] Después de verificarlo, el issue dice **Closed** y la tarjeta aparece en **Done**.

**¿No encuentras el issue al pegar el enlace?** Verifica que puedes abrir su URL con tu cuenta, que el tablero es tuyo y que el issue está en tu repositorio. Si el tablero no se actualiza al cerrar el issue, revisa **Workflows** y el campo **Status**; no hace falta activar automatizaciones para practicar.

[Crear un proyecto](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project) · [Añadir elementos](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project) · [Estados y sincronización](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses)
