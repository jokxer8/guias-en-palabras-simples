# 06 · Revierte un cambio ya registrado

[Anterior](05-integra-una-rama-y-comprueba-que-llego.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](07-conecta-tu-repositorio-con-un-remoto-privado.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras historial y selección de cambio.

`git revert` genera nuevo commit inverso; `--no-edit` conserva mensaje propuesto; `HEAD` refiere a registro actual; identificador permite elegir otro.

**Predice antes de comprobar:** Predice contenido e historial después de revertir el último; distingue revertir de borrar.

Agregaste un cuaderno por error y ese cambio ya tiene su registro. Quieres quitarlo de la lista, pero dejar constancia de lo ocurrido.

En el capítulo 05 quedó guardado el cuaderno. `git log` permite identificar ese registro y `HEAD` señala el registro actual. `git revert` prepara el cambio contrario; con `--no-edit`, Git guarda el mensaje que genera. La diferencia con borrar es que el primer registro seguirá siendo visible.

## ¿Por qué?

En una historia compartida, reemplazar el pasado complica el trabajo de quien ya lo descargó.

## ¿Para qué?

`git revert` crea un registro nuevo que aplica el cambio inverso.

## ¿Cómo?

```text
A: Lápiz → B: Lápiz + Cuaderno → C: Lápiz otra vez. Los tres registros permanecen.
```

Continúa solo en la carpeta temporal del capítulo 05. Primero confirma que estás en `principal` y que el mensaje más reciente es `Agrega un cuaderno`. Si no coincide, no uses `HEAD`.

```bash
git branch --show-current
git status --short
git log -1 --oneline
```

Con la salida esperada y sin cambios pendientes:

```bash
git revert --no-edit HEAD
cat lista.txt
git log -3 --oneline
```

`HEAD` señala aquí el registro actual; `--no-edit` conserva el mensaje generado por Git.

## ¿Cuándo usarlo?

Cuando necesitas corregir un registro concreto sin borrar la evidencia del cambio original.

**Ponlo a prueba:** Antes de ejecutar la reversión, predice qué quedará en la lista y qué quedará en el historial. Si en otra práctica el último registro añadiera una regla y el penúltimo añadiera el cuaderno, explica cuál identificarías para deshacer solo lo del cuaderno.

## Comprueba el resultado

La lista vuelve a tener solo Lápiz. El historial incluye el registro del cuaderno y uno nuevo que lo revierte.

## Un paso más

Si después de aquel registro hubo otros, busca su identificador con `git log` y revierte ese identificador, no `HEAD`. Un conflicto es motivo para detenerte y revisar, no para borrar el historial.

**Referencia:** [documentación oficial](https://git-scm.com/docs/git-revert).

**Verificación editorial:** práctica reproducida con datos desechables.

### Mapa de la idea · Recuperación conservando historial

Lee el recorrido sin asumir un resultado: Cambio registrado → Reversión registrada → Historial conservado → Comprueba estado y contenido.

~~~mermaid
flowchart LR
 A["Cambio registrado"] --> B["Reversión registrada"] --> C["Historial conservado"] --> D["Comprueba estado y contenido"]
~~~

## Tres retos independientes

Para el fácil, error «Fecha errónea». En el intermedio primer cambio «Sala B», segundo «Hora 15» en otro archivo. En el difícil, la misma línea pasa de «Hora 8» a «Hora 9» y después a «Hora 10».

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Registra una línea errónea y revierte HEAD. **Aceptación:** Compara el texto de los dos registros y recupera su historial para demostrar que ambos existen.

### Intermedia · transfiere

Registra dos cambios no relacionados; revierte solo primero por identificador. **Aceptación:** Identifica por hash el registro que debes deshacer; comprueba ambos cambios por separado y el historial posterior.

### Difícil · decide

Si dos cambios dependen del mismo texto, explica por qué no asegurar una reversión limpia; diseña comprobación. **Aceptación:** Describe una condición concreta de conflicto, qué estado revisarías y la evidencia necesaria antes de completar la reversión.

**Diagnóstico:** Si la reversión no cambia lo esperado, revisa hash objetivo y estado; si aparece conflicto, deténte.

[Pistas graduales](../practicas/06-pistas-3-0.md) · [Rectifica tu solución](../practicas/06-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Registra «Fecha errónea» en práctica; revierte y verifica que sigue visible el commit original.
- 7 días: Añade «Sala B» y después «Hora 15» en registros separados; revierte solo Sala y comprueba que Hora sigue.
- 30 días: Si dos cambios tocaron la línea «Hora 10» pasando a 11 y luego a 12, explica el riesgo de revertir el primero.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 04–06](../EVALUACION-ACUMULATIVA.md#tramo-04-06). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar revert, identificador, historial intacto y conflicto y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](04-crea-una-rama-local.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 07](07-conecta-tu-repositorio-con-un-remoto-privado.md).
