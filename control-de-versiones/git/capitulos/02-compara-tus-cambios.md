# 02 · Compara antes de registrar un cambio

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Anterior: primer historial](01-primer-historial-local.md)

**Meta:** ver qué línea cambió y distinguir una edición pendiente de un cambio listo para guardar.

## Antes de empezar

Vas a añadir una tarea a la lista del capítulo anterior y comprobar qué se guardaría. `git status --short` te dice si hay cambios; `git diff` te muestra las líneas que cambiaste y todavía no preparaste. Después de elegir el cambio con `git add`, lo puedes ver con `git diff --staged`. Las dos comparaciones son de solo lectura: ninguna crea un registro del historial.

La comparación tiene dos puntos de partida. `git diff` compara el archivo que estás editando con lo preparado; `git diff --staged` compara lo preparado con el último registro. Si editas el archivo una segunda vez sin prepararlo otra vez, puedes tener diferencias en ambas vistas.

## Qué cambió en tu lista

**¿Por qué?** Un mensaje como «Actualiza la lista» no te dice qué texto cambió exactamente.

**¿Para qué?** La comparación te permite leer el cambio antes de registrarlo.

**¿Cómo?** Vuelve a la carpeta del capítulo 01 y confirma que `git status --short` no muestra nada. Si ves cambios, no los borres: comprueba si estás en la carpeta de práctica correcta. Agrega una línea a tu lista y compárala:

~~~bash
printf '%s\n' '- Comprobar los enlaces' >> tareas.txt
git diff -- tareas.txt
~~~

En el resultado, busca `+` al comienzo de la línea nueva; las líneas de cabecera también usan ese signo, así que identifica el texto de tu tarea.

**¿Cuándo usarlo?** Antes de preparar un cambio, para evitar guardar una edición que no esperabas.

## Dónde quedó el cambio elegido

**¿Por qué?** Después de preparar el archivo, la primera comparación ya no muestra esa misma edición. El cambio no se perdió: está preparado.

**¿Para qué?** Puedes comprobar con precisión lo que entrará en el siguiente commit.

**¿Cómo?** Ejecuta:

~~~bash
git add -- tareas.txt
git diff -- tareas.txt
git diff --staged -- tareas.txt
~~~

Si la segunda comparación muestra solo tu tarea nueva, registra y verifica el cambio:

~~~bash
git commit -m 'Añade la comprobación de enlaces'
git log -2 --oneline
git status --short
~~~

**¿Cuándo usarlo?** Justo antes de confirmar un cambio que quieres conservar.

~~~mermaid
flowchart LR
 A["Archivo editado"] -->|"git add"| B["Cambio preparado"]
 B -->|"git commit"| C["Historial"]
 A --- D["git diff: lo que falta preparar"]
 B --- E["git diff --staged: lo que vas a registrar"]
~~~

**Ponlo a prueba:** Como variante en tu carpeta de práctica, prepara una tarea y después añade otra distinta sin volver a ejecutar `git add`. Antes de mirar las dos comparaciones, señala cuál tarea esperas ver en cada una y cuál entraría en el próximo registro. No registres ambas por accidente.

**Comprueba:** antes de registrar, solo la comparación de cambios preparados debe mostrar la nueva tarea, siempre que no hayas vuelto a editar el archivo. Al final, el historial debe mostrar dos registros y el estado debe estar limpio.

**Fuente:** [Manual de git diff](https://git-scm.com/docs/git-diff).

[Siguiente: capítulo 03](03-ignora-archivos-generados.md)
