# 05 · Organiza tus tareas con GitHub Projects

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-ramas-y-pull-requests.md) · [Siguiente →](06-tu-primera-release.md)

**Antes de empezar:** Confirma que el enlace a `ejemplo.md` ya funciona. El tablero también debe ser privado. Consulta: [04](04-ramas-y-pull-requests.md).

**Meta:** organizar una tarea de comprobación en tu repositorio privado `mi-primer-proyecto` y comprobar en el tablero y en el issue que terminó. **Tiempo estimado:** 10–15 minutos. En la guía anterior confirmaste que el enlace del README abre `ejemplo.md`. Aquí comprobarás algo distinto: cómo se ven las casillas dentro del archivo.

## En palabras simples

Las imágenes de los pasos son **maquetas de la interfaz**, con datos de práctica. [Consulta la pantalla o el paso oficial: crea un Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project).

El **issue** dice qué hay que hacer y guarda la conversación. El **tablero** muestra en qué etapa va esa misma tarea. Agregar un issue al tablero no crea una copia.

![Maqueta del tablero: una tarjeta pasa de Por hacer a En progreso y luego a Hecho. El número del issue no cambia.](../../../assets/tablero-projects.svg)

**Status** es el campo que coloca la tarjeta en una columna. **Open** y **Closed** son estados de la ficha. Por ejemplo, ver una tarjeta en **Done** no demuestra por sí solo que alguien abrió el archivo y comprobó las dos casillas.

## 1. Crea un tablero privado

- **¿Por qué?** Una lista de issues no siempre deja claro qué empezaste y qué sigue pendiente.
- **¿Para qué?** Para ver tus tareas agrupadas por etapa.
- **¿Cómo?** Abre tu perfil de GitHub y entra en **Projects → New project**. Elige **Board**, escribe `Mi lista de estudio` como nombre y pulsa **Create project**. No importes todo el repositorio para este ejercicio. En la configuración del proyecto verifica que la visibilidad sea **Private**. Busca las columnas **Todo**, **In progress** y **Done** (Por hacer, En progreso y Hecho).
- **¿Cuándo usarlo?** Cuando tienes varias tareas o necesitas coordinar qué se está haciendo. Un solo issue puede bastar para una tarea suelta.

![Maqueta: Tu perfil › Projects › New project. Empieza con la vista Board. Busca Todo, In progress y Done.](../../../assets/interfaz/05-1-crear-tablero.svg)

## 2. Agrega una tarea sin duplicarla

- **¿Por qué?** Dos issues para el mismo trabajo separan el contexto y dificultan saber cuál cerrar.
- **¿Para qué?** Para ver en el tablero el mismo issue que vive en el repositorio.
- **¿Cómo?** En el repositorio de práctica, registra `Comprobar las casillas de la lista` si aún no has hecho esa revisión. Escribe: «Al abrir ejemplo.md en la rama principal, “Crear mi primer repositorio” se ve marcada y “Repasar GitHub” se ve sin marcar». Si ya tienes un issue abierto para esa tarea, usa ese. Copia su URL, vuelve al tablero y usa **+ Add item** en **Todo**. Pega la URL y elige el issue encontrado. Como alternativa, abre el issue y usa **Projects** en su barra lateral para elegir el tablero. No elijas crear un borrador. Opcional: agrega del mismo modo el issue cerrado «Agregar un ejemplo al README» en **Done** para ver la diferencia.
- **¿Cuándo usarlo?** Cuando el trabajo ya está registrado y quieres incluirlo en tu planificación.

![Maqueta: Projects › Tablero › Todo. Pega la URL y elige el issue encontrado. Al abrir la tarjeta ves el mismo issue.](../../../assets/interfaz/05-2-agregar-issue.svg)

## 3. Mueve la tarjeta y comprueba el cierre

- **¿Por qué?** El campo **Status** del tablero y el estado **Open/Closed** del issue pueden cambiar juntos o por separado, según la configuración.
- **¿Para qué?** Para que el tablero indique el progreso sin dar por terminada una tarea que no comprobaste.
- **¿Cómo?** Mueve la tarjeta a **In progress** al empezar. Si no puedes arrastrarla, abre la tarjeta y cambia el campo **Status**. Abre `ejemplo.md` en la rama principal y mira las dos casillas. Si se ven en el estado descrito en el issue, vuelve a la ficha, anota el resultado y ciérrala si sigue abierta. Comprueba si el tablero lo movió a **Done**; si no, ajusta el campo manualmente. Si una casilla no se ve como esperabas, deja el issue abierto y anota cuál.
- **¿Cuándo usarlo?** Cada vez que empieces una tarea o confirmes que cumple su criterio de cierre.

![Maqueta: Projects › Done  +  Issues › Ficha. Mira las dos pantallas después de verificar. No uses solo la columna para darlo por cerrado.](../../../assets/interfaz/05-3-verificar-cierre.svg)

**Ponlo a prueba:** Al comprobar tu decisión de mover la tarjeta, anota qué resultado concreto justifica que el trabajo pase a Hecho. Explica qué harías si la tarjeta ya está allí pero una casilla no coincide.

## Comprueba que funcionó

- [ ] La tarjeta abre el issue original, con el mismo número y URL.
- [ ] En `ejemplo.md` hay una casilla marcada y otra pendiente, con los rótulos indicados en el issue.
- [ ] Después de verificarlo, el issue dice **Closed** y la tarjeta aparece en **Done**.

**¿No encuentras el issue al pegar el enlace?** Verifica que puedes abrir su URL con tu cuenta, que el tablero es tuyo y que el issue está en tu repositorio. Si el tablero no se actualiza al cerrar el issue, revisa **Workflows** y el campo **Status**; no hace falta activar automatizaciones para practicar.

[Crear un proyecto](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project) · [Añadir elementos](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project) · [Automatizaciones del tablero](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations)
