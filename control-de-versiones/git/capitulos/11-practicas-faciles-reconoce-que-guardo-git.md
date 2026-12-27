# 11 · Prácticas fáciles: reconoce qué guardó Git

[Anterior](10-entrega-y-recupera-una-version.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras estado, historial, rama y remoto.

`status` muestra trabajo actual; `diff --staged` muestra selección; `show` lee archivo histórico sin cambiar rama.

**Predice antes de comprobar:** Predice qué texto recupera una etiqueta mientras el archivo tiene cambios no registrados.

Te entregan una carpeta y te dicen que todo está guardado. Antes de confiar, averigua qué existe solo en tu carpeta, qué está preparado y qué quedó registrado.

Repasa tus tres fuentes de evidencia: `git status` te orienta sobre el estado, `git diff --staged` muestra lo preparado y `git show` puede leer una versión guardada. No necesitas una receta nueva: decide cuál consulta contesta cada pregunta y luego contrasta el resultado.

## ¿Por qué?

Guardar un archivo no lo incorpora al historial de Git.

## ¿Para qué?

Distinguir carpeta de trabajo, zona de preparación y registro. Un remoto es otra copia del repositorio; en esta práctica también está en tu equipo.

## ¿Cómo?

Crea un repositorio desechable y observa tres vistas distintas antes de cambiar nada más.

![A: Tres estados; B: Una etiqueta; C: Otra copia](../assets/11-esquema.svg)

### 1. Clasifica sin registrar

Escribe dos versiones de `lista.txt`: una preparada y otra posterior solo en la carpeta. Añade `ruido.log` a una regla de ignorados. Identifica los tres estados.

**Cómo sabes que lo lograste:** Nombra qué versión vería alguien que revise lo preparado y cuál no saldría en el próximo registro.

### 2. Encuentra la entrega

Compara la etiqueta `inicio`, la rama `consulta` y el trabajo actual. Identifica qué comparten y qué no.

**Cómo sabes que lo lograste:** Muestra la línea registrada en `inicio` sin cambiar de rama.

### 3. Comprueba la otra copia

Consulta un remoto local de práctica a partir de la rama `main`.

**Cómo sabes que lo lograste:** El remoto apunta al mismo identificador que tu `main`, no incluye cambios sin registrar.

## ¿Cuándo usarlo?

Antes de registrar, revisar una entrega o comprobar qué llegó a otra copia.

**Antes de rectificar:** Si dos consultas muestran textos distintos para el mismo nombre de archivo, indica cuál estado explica la diferencia. Conserva esa explicación junto a las salidas, no solo los comandos.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](11-practicas-faciles-reconoce-que-guardo-git-pistas.md) si te atoras y [Rectifica tu solución](11-practicas-faciles-reconoce-que-guardo-git-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

El texto de un archivo y su versión en el historial pueden diferir aunque tengan el mismo nombre.

[Referencia técnica oficial](https://git-scm.com/docs/git-status).

## Tres retos independientes

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Lista registrada A; prepara B y añade C sin preparar. **Aceptación:** Presenta el estado inicial y las dos comparaciones con su referencia de origen y su texto.

### Intermedia · transfiere

Pon etiqueta a versión inicial, registra cambio y lee etiqueta. **Aceptación:** Anota la etiqueta, el texto consultado y la rama actual antes y después de leer la versión.

### Difícil · decide

Compara identificador de remoto y local tras una edición no registrada. **Aceptación:** Compara los identificadores de ambas copias y el estado del trabajo local; explica qué contenido puede estar fuera de lo enviado.

**Diagnóstico:** Si dos salidas difieren, busca qué estado representa cada una.

[Pistas graduales](../practicas/11-pistas-3-0.md) · [Rectifica tu solución](../practicas/11-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Lista X registrada, Y preparada, Z solo editada: señala cada estado.
- 7 días: Etiqueta versión X, registra Y y lee etiqueta sin cambiar rama.
- 30 días: Remote main coincide con HEAD, añades Z sin commit; documenta qué verá otra copia.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 12](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado.md).
