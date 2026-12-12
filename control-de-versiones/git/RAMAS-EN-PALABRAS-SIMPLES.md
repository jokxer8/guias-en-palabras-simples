# ¿Qué rama uso para este cambio?

[← Git desde cero](README.md) · [Crear una rama (04)](capitulos/04-crea-una-rama-local.md) · [Integrar una rama (05)](capitulos/05-integra-una-rama-y-comprueba-que-llego.md)

Una rama te permite probar un cambio sin incorporarlo todavía a la versión base. Si vas a corregir un cálculo, una rama llamada `fix/total` explica su propósito. Git no le da un comportamiento especial por llamarse así.

![Flujo básico: rama base, rama de trabajo, revisión e integración. Los prefijos nombran el cambio. Las ramas de integración, preparación de versiones y urgencias son opcionales.](assets/mapa-de-ramas.svg)

## Empieza por lo sencillo

1. **Identifica la rama base.** Suele llamarse `main`, pero confirma cuál usa tu proyecto. Que sea la rama principal no garantiza que esté desplegada en producción.
2. **Abre una rama corta para el cambio.** Usa un nombre que se entienda, por ejemplo `docs/ramas`. Revisa primero `git status` para no arrastrar cambios pendientes por accidente.
3. **Guarda y comprueba.** Revisa qué cambió y corre las pruebas apropiadas. Si el proyecto usa GitHub y pide revisión, abre una propuesta de cambio (*pull request*).
4. **Integra según las reglas del equipo.** En la práctica local, eso lo aprendes en el capítulo 05. En equipo, espera las revisiones y comprobaciones exigidas antes de fusionar.

## Nombra la rama por el trabajo

| Si vas a… | Un nombre posible |
| --- | --- |
| Añadir una función | `feature/lista` |
| Arreglar un error | `fix/total` o `bugfix/total`, según la convención |
| Aclarar la documentación | `docs/ramas` |
| Aplicar mantenimiento | `chore/formato` |

Son ejemplos, no tipos de ramas instalados en Git. En `feature/*`, el asterisco significa «pon aquí un nombre concreto». La palabra antes de la barra tampoco cambia cómo funciona Git.

## ¿Cuándo usar un flujo con más ramas?

- **`develop`** puede servir como punto de integración si el proyecto mantiene el desarrollo separado de su rama de entregas.
- **`release/*`** puede aislar la preparación de una versión mientras sigue el trabajo en otros cambios. Una rama puede avanzar; una [etiqueta de entrega](capitulos/10-entrega-y-recupera-una-version.md) identifica un punto del historial.
- **`hotfix/*`** puede identificar una corrección urgente de una versión ya publicada. El nombre no autoriza saltarse las pruebas ni las protecciones.

Si estás aprendiendo o tu proyecto no necesita mantener varias versiones a la vez, empieza con una base y ramas de trabajo. Agrega una rama adicional solo si puedes explicar qué problema resuelve.

## Pruébalo en una carpeta de práctica

Sigue los capítulos [04](capitulos/04-crea-una-rama-local.md) y [05](capitulos/05-integra-una-rama-y-comprueba-que-llego.md) usando `docs/ramas` como nombre de la rama de trabajo. Antes de integrar, confirma que el cambio registrado aparece al consultar esa rama y no al consultar la base. Después de integrar, confirma que también aparece en la base. No necesitas GitHub para comprobarlo.

**Para ampliar:** [Pro Git: flujos de trabajo con ramas](https://git-scm.com/book/es/v2/Ramificaciones-en-Git-Flujos-de-Trabajo-Ramificados) · [Flujo de GitHub](https://docs.github.com/es/get-started/using-github/github-flow).
