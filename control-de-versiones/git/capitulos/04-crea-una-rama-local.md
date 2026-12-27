# 04 · Crea una rama para probar una idea

[← Capítulo 03](03-ignora-archivos-generados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras estado limpio y registro.

Rama = referencia a un registro; `git branch --show-current` muestra nombre; `switch -c` crea y abre; `switch nombre` cambia a una existente.

Para editar con terminal, `printf` produce texto y `>>` lo añade; con editor, añade la línea sin reemplazar el archivo. `--` separa opciones de la ruta, `log -1 --oneline` muestra el último registro resumido.

**Predice antes de comprobar:** Predice en qué rama verás una nueva línea tras registrar en la rama de ensayo.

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

Abre `tareas.txt` en el editor, agrega «Ensayar un nuevo título» al final y guarda.

Ya en `practica-lista`, agrega una tarea ficticia a `tareas.txt` sin reemplazar su contenido.

```bash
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

## Tres retos independientes

Llama base a la rama de partida en esta maqueta; usa el nombre real que muestra Git al ejecutar en una carpeta desechable. Para el difícil, edita una línea «Prueba» sin preparar ni registrar.

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Anota base; abre ensayo, comprueba nombre; vuelve a base sin editar. **Aceptación:** Anota los nombres de la rama inicial y de ensayo, y compara ambos identificadores antes de editar.

### Intermedia · transfiere

Registra «Agenda» en una rama y vuelve a base; conserva comprobaciones. **Aceptación:** Comprueba el contenido en la rama de ensayo y en la base; conserva los identificadores de cada una.

### Difícil · decide

Un colega abre la base pero el cambio sigue sin registrar; explica por qué no basta cambiar de rama y prueba segura. **Aceptación:** Presenta el estado anterior al cambio de rama y explica el riesgo de transportar modificaciones pendientes; decide un paso que las preserve.

**Diagnóstico:** Si al volver a base aparece una advertencia, mira cambios pendientes y detente.

[Pistas graduales](../practicas/04-pistas-3-0.md) · [Rectifica tu solución](../practicas/04-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Dibuja rama base y ensayo nacidas del mismo registro A; abre ensayo y vuelve sin cambios.
- 7 días: En ensayo registra «Notas» y conserva la versión base intacta; compara los dos historiales.
- 30 días: Un archivo editado sin registrar aparece al cambiar rama; distingue qué está en historial y conserva edición sin forzar cambio.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 04–06](../EVALUACION-ACUMULATIVA.md#tramo-04-06). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 05](05-integra-una-rama-y-comprueba-que-llego.md).
