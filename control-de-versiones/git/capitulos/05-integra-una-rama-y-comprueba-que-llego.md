# 05 · Integra una rama y comprueba qué llegó

[Anterior](04-crea-una-rama-local.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](06-revierte-un-cambio-ya-registrado.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras rama abierta y rama base.

`merge --ff-only` solo avanza el puntero sin registro de fusión si destino es antecesor; `cat` lee texto en shell compatible.

Preparación auxiliar: `mktemp -d` crea carpeta desechable; `$()` usa su nombre como texto, comillas conservan la ruta con espacios; `cd` entra; `init -b principal` fija la rama inicial; `config --local` restringe identidad a ese repositorio. `printf` escribe texto, `>` reemplaza solo archivo ficticio nuevo y `>>` añade. `commit -am` prepara modificaciones de archivos ya seguidos y registra con mensaje; no agrega archivos nuevos. Si el ejemplo usa comandos de shell que no conoces, realiza los cambios de texto con un editor siguiendo el mismo contenido.

**Predice antes de comprobar:** Predice qué puntero cambia al fusionar una rama adelantada; cambia la base para producir divergencia en ensayo separado.

Tienes un cambio en otra rama. Ahora quieres incorporarlo a la lista principal sin perder los registros anteriores.

Recupera la idea del capítulo 04: cada rama señala el último registro de su línea de trabajo. Aquí `git merge --ff-only` pide a Git que adelante **la rama que está abierta** hasta el registro de otra, pero solo si puede hacerlo siguiendo una historia sin bifurcaciones. `cat` muestra el archivo y `git log` permite contrastar el historial.

## ¿Por qué?

Fusionar sin mirar en qué rama estás puede modificar la rama equivocada.

## ¿Para qué?

Una fusión incorpora a la rama actual los cambios registrados en otra rama.

## ¿Cómo?

```text
Rama base: A. Rama de trabajo: A → B. Después: ambas apuntan a B.
```

En Bash, abre un repositorio nuevo en una carpeta temporal. Estos comandos no conectan con GitHub.

```bash
cd "$(mktemp -d)"
git init -b principal
git config --local user.name 'Guía de práctica'
git config --local user.email 'practica@example.invalid'
printf 'Lápiz\n' > lista.txt
git add lista.txt
git commit -m 'Crea la lista'
git switch -c agrega-cuaderno
printf 'Cuaderno\n' >> lista.txt
git commit -am 'Agrega un cuaderno'
git switch principal
git status --short
git merge --ff-only agrega-cuaderno
git branch --show-current
cat lista.txt
git log -2 --oneline
```

Si `git status --short` muestra cambios, detente antes de fusionar.

## ¿Cuándo usarlo?

Cuando el cambio de práctica ya está guardado y el árbol de trabajo está limpio.

**Ponlo a prueba:** Antes de fusionar, explica por qué abrir `principal` es necesario. Luego predice qué pasaría si también hubieras guardado un cambio nuevo solo en `principal`: en ese caso `--ff-only` no puede hacer el avance directo.

## Comprueba el resultado

La rama actual dice `principal`, la lista tiene Lápiz y Cuaderno, y el historial conserva ambos registros.

## Un paso más

`--ff-only` solo adelanta la rama cuando no hay divergencia. Si falla, mira el historial de ambas ramas; no fuerces la operación.

**Referencia:** [documentación oficial](https://git-scm.com/docs/git-merge).

**Verificación editorial:** práctica reproducida con datos desechables.

### Mapa de la idea · Historia de rama

Lee el recorrido sin asumir un resultado: Rama base → Rama de trabajo → Integración → Comprueba ambas historias.

~~~mermaid
flowchart LR
 A["Rama base"] --> B["Rama de trabajo"] --> C["Integración"] --> D["Comprueba ambas historias"]
~~~

## Tres retos independientes

Parte de un registro común con «Agenda». En la intermedia la rama de ensayo recibe dos commits distintos: «Sala B», «Hora 9». En la difícil, base recibe «Sala C» y ensayo «Hora 8».

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Base sin cambios; integra una rama con nota «Hora 9». **Aceptación:** Anota los identificadores de destino y origen antes y después de integrar; comprueba que el texto solicitado quedó en destino.

### Intermedia · transfiere

Crea rama con dos registros e integra desde base. **Aceptación:** Conserva los dos identificadores del ensayo y demuestra que ambos aparecen en el historial de destino después de integrar.

### Difícil · decide

Base y ensayo registraron cambios distintos. Intenta ff-only solo en carpeta ficticia y documenta decisión. **Aceptación:** Registra las referencias divergentes, el mensaje observado o previsto en maqueta y la decisión que evita forzar la integración.

**Diagnóstico:** Si ff-only rechaza, no fuerces; comprueba rama/historia y cambios propios.

[Pistas graduales](../practicas/05-pistas-3-0.md) · [Rectifica tu solución](../practicas/05-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Integra desde base una rama con nueva línea «Sala D»; verifica texto e historial.
- 7 días: Crea ensayo con dos registros «Plano» y «Horario», integra y confirma ambos mensajes.
- 30 días: Base recibe «Sala C» y ensayo «Hora 8» desde un origen común; prueba la posibilidad de avance directo sin descartes.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 04–06](../EVALUACION-ACUMULATIVA.md#tramo-04-06). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 06](06-revierte-un-cambio-ya-registrado.md).
