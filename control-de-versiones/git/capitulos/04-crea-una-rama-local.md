# 04 · Crea una rama para probar una idea

[← Capítulo 03](03-ignora-archivos-generados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Quieres probar un cambio en tu lista sin tocar la versión que ya funciona.

**Meta:** Aísla una mejora y verifica en qué historial quedó.  
**Antes de empezar:** Usa el repositorio local del capítulo 03. Si `git status --short` muestra cambios pendientes, detente antes de cambiar de rama.

> [Mapa de ramas: qué nombre usar y cuándo](../RAMAS-EN-PALABRAS-SIMPLES.md)

Una rama es un nombre que señala un registro y avanza cuando registras cambios en ella. `git branch --show-current` te dice cuál tienes abierta; `git switch -c` crea otra desde el punto actual y pasa a trabajar allí. Al principio, los dos nombres señalan el mismo registro.

## 1. Separa el ensayo de la base

- **¿Por qué?** Una rama señala la línea de trabajo donde quedarán los nuevos registros.
- **¿Para qué?** Probar una idea y volver a la base sin integrarla todavía.
- **¿Cómo?** Anota la rama inicial con `git branch --show-current`. Si la salida está vacía, detente. Luego crea y abre una rama nueva con `git switch -c practica-lista`.
- **¿Cuándo usarlo?** Cuando empiezas un cambio que quieres revisar por separado.

```mermaid
flowchart LR
    A["Rama base"] --> B["Crea otra rama desde el mismo registro"] --> C["La prueba queda en la rama nueva"]
```

**El recorrido en texto:** Rama base → Crea otra rama desde el mismo registro → La prueba queda en la rama nueva.

## Práctica

Ya en `practica-lista`, agrega una tarea ficticia a `tareas.txt` sin reemplazar su contenido.

```bash
printf '%s\n' 'Ensayar un nuevo título' >> tareas.txt
git diff -- tareas.txt
git add -- tareas.txt
git commit -m 'Prueba una tarea en una rama local'
git log -1 --oneline
```

Anota el identificador. Ejecuta `git switch -` solo si venías de la rama inicial y no cambiaste a otra entre medias. Comprueba con `git branch --show-current` y `git log -1 --oneline` que volviste a la base y que allí no es el mismo registro. La rama de práctica sigue disponible.

**Ponlo a prueba:** Imagina que alguien abre la rama base después de tu primer registro en `practica-lista`. Predice si esa persona verá la tarea nueva y cómo lo demostrarías sin borrar ni integrar la rama.

## Un paso más

Volver a la base no integra ni borra tu ensayo. No uses opciones de forzado si Git se niega a cambiar de rama.

**Fuente de consulta:** [Manual oficial de Git](https://git-scm.com/docs/git-switch).

[Siguiente: 05 · Integra una rama y comprueba qué llegó](05-integra-una-rama-y-comprueba-que-llego.md)
