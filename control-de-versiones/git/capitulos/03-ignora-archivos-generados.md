# 03 · Ignora archivos generados sin perderlos

[← Capítulo 02](02-compara-tus-cambios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 04](04-crea-una-rama-local.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras diferencia entre trabajo y registro.

`.gitignore` es texto; `/` inicial limita a raíz y final indica carpeta; `git status --ignored` permite observar exclusiones; no desregistra archivos ya seguidos.

`mkdir` crea una carpeta; `&&` sigue solo si la orden anterior tuvo éxito; `>` escribe sustituyendo el contenido, por eso se usa solo con archivos nuevos. `check-ignore -v` muestra la regla que coincide. Puedes crear carpeta y archivos desde el explorador y editor, y ejecutar solo las consultas Git.

**Predice antes de comprobar:** Predice qué pasa con un informe en la carpeta ignorada y otro en raíz.

Los informes temporales se mezclan con tu lista de tareas. No necesitas borrarlos para que Git deje de sugerirlos.

**Meta:** Evita que salidas reproducibles entren al historial.  
**Antes de empezar:** Con el repositorio de práctica del capítulo 02, confirma con `git status --short` que no hay cambios pendientes. Si ya existe `.gitignore` o `salida-practica`, detente: no los sobrescribas.

`.gitignore` es un archivo de reglas, no un comando para eliminar cosas. `git check-ignore -v` le pregunta a Git qué regla hizo que ignore una ruta; `git status --short` permite ver el efecto. La regla de este ejemplo solo cubre los archivos nuevos dentro de la carpeta indicada.

## 1. Decide qué debe quedarse fuera

- **¿Por qué?** Un informe que se puede regenerar no es lo mismo que el archivo que lo produce.
- **¿Para qué?** Mantener pequeño y legible el historial.
- **¿Cómo?** Crea una regla `/salida-practica/` en `.gitignore`. La barra inicial la limita a la raíz; la final indica una carpeta.
- **¿Cuándo usarlo?** Cuando una herramienta genera archivos desechables o repetitivos.

```mermaid
flowchart LR
    A["Archivo nuevo"] --> B["¿Coincide con la regla?"] --> C["Git lo omite; sigue en disco"]
```

**El recorrido en texto:** Archivo nuevo → ¿Coincide con la regla? → Git lo omite; sigue en disco.

## Práctica

Crea una carpeta nueva, una salida inventada y la regla; ejecuta estas líneas por orden, deteniéndote si falla la creación.

Crea `salida-practica` desde el explorador, guarda `informe.txt` con «Informe inventado». En la raíz crea `.gitignore` con `/salida-practica/`. No sobrescribas archivos existentes.

```bash
git check-ignore -v -- salida-practica/informe.txt
git status --short
```

Comprueba que Git muestra la regla y que el estado señala `.gitignore` como nuevo, no el informe. Abre el informe para ver que sigue ahí. Si coincide, registra solo la regla con `git add -- .gitignore` y `git commit -m 'Ignora la salida del ejercicio'`.

**Ponlo a prueba:** Predice si la regla también ignoraría una nota llamada `informe.txt` guardada en la raíz, fuera de `salida-practica`. Explica qué parte de la regla respalda tu respuesta antes de comprobarla.

## Un paso más

`.gitignore` no retira del historial un archivo ya registrado ni protege secretos. Este ejercicio solo trabaja con archivos nuevos.

**Fuente de consulta:** [Manual oficial de Git](https://git-scm.com/docs/gitignore).

## Tres retos independientes

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Ignora /temporal/ y crea temporal/a.txt y nota.txt. **Aceptación:** Muestra la regla aplicada al archivo de temporal y evidencia de que ambos archivos siguen en disco; distingue sus estados en Git.

### Intermedia · transfiere

Crea regla /salida/ y archivo informe.txt tanto dentro como fuera. **Aceptación:** Comprueba las dos rutas con el mismo nombre e indica el alcance de la regla de raíz.

### Difícil · decide

Un informe ya registrado se modifica tras crear .gitignore: explica por qué sigue apareciendo y qué no debes hacer sin autorización. **Aceptación:** Contrasta el estado antes y después de añadir la regla y explica si el archivo ya formaba parte del historial; no elimines ni alteres historial.

**Diagnóstico:** Si el archivo sigue apareciendo como modificado, comprueba si ya estaba registrado.

[Pistas graduales](../practicas/03-pistas-3-0.md) · [Rectifica tu solución](../practicas/03-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Crea regla /salida/ en maqueta; compara salida/a.log con a.log fuera.
- 7 días: Registra plan.txt, después ignora /temporal/ y crea temporal/copia.txt; comprueba qué se conserva y qué se registra.
- 30 días: Un archivo informe.txt ya seguido aparece modificado pese a nueva regla; explica qué comprobar y qué no alterar.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 01–03](../EVALUACION-ACUMULATIVA.md#tramo-01-03). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar .gitignore, regla de raíz, archivos ignorados y seguidos y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](01-primer-historial-local.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 04](04-crea-una-rama-local.md).
