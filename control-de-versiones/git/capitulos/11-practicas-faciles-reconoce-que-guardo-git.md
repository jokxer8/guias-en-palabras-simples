# 11 · Prácticas fáciles: reconoce qué guardó Git

[Anterior](10-entrega-y-recupera-una-version.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado.md)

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
