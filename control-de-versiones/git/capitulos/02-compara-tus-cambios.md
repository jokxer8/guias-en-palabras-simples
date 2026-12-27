# 02 · Compara antes de registrar un cambio

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Anterior: primer historial](01-primer-historial-local.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras archivo editado, preparado y registrado.

`git diff` contrasta trabajo con selección; `--staged` compara selección con último commit; los signos + y − identifican líneas añadidas y retiradas.

`--` separa las opciones de los nombres de archivos; `printf '%s\n'` imprime cada texto seguido de salto, y `>>` añade a un archivo. Si no usas una terminal compatible, abre tareas.txt con el editor y agrega la línea al final; no la sobrescribas. `-m` añade el mensaje, `log -2 --oneline` limita el historial a dos registros resumidos.

**Predice antes de comprobar:** Predice dos comparaciones antes de preparar una edición, modifícala después.

**Meta:** ver qué línea cambió y distinguir una edición pendiente de un cambio listo para guardar.

## Antes de empezar

Vas a añadir una tarea a la lista del capítulo anterior y comprobar qué se guardaría. `git status --short` te dice si hay cambios; `git diff` te muestra las líneas que cambiaste y todavía no preparaste. Después de elegir el cambio con `git add`, lo puedes ver con `git diff --staged`. Las dos comparaciones son de solo lectura: ninguna crea un registro del historial.

La comparación tiene dos puntos de partida. `git diff` compara el archivo que estás editando con lo preparado; `git diff --staged` compara lo preparado con el último registro. Si editas el archivo una segunda vez sin prepararlo otra vez, puedes tener diferencias en ambas vistas.

## Qué cambió en tu lista

**¿Por qué?** Un mensaje como «Actualiza la lista» no te dice qué texto cambió exactamente.

**¿Para qué?** La comparación te permite leer el cambio antes de registrarlo.

**¿Cómo?** Vuelve a la carpeta del capítulo 01 y confirma que `git status --short` no muestra nada. Si ves cambios, no los borres: comprueba si estás en la carpeta de práctica correcta. Agrega una línea a tu lista y compárala:

Abre `tareas.txt` en el editor, agrega `- Comprobar los enlaces` al final y guarda.

~~~bash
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

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** antes de la segunda edición, diff normal queda vacío y staged muestra la tarea preparada. Tras añadir otra tarea sin preparar, diff normal muestra esa segunda tarea y staged conserva la primera. Si registras ahora, el historial incorpora solo la preparada y la segunda queda pendiente. El estado no está limpio hasta registrar o tratar esa edición según el objetivo; no la borres para lograr una salida vacía.

</details>

**Fuente:** [Manual de git diff](https://git-scm.com/docs/git-diff).

## Tres retos independientes

Usa tareas.txt inicialmente con «Agenda»; parte de un commit limpio. En cada reto guarda nuevas líneas al final, no reemplaces el texto. Para el reto intermedio parte del estado final del fácil (Papel escrito pero todavía no preparado); para el difícil reproduce exactamente el estado de la intermedia.

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

En lista registrada, añade «Papel» sin preparar; guarda ambas salidas. **Aceptación:** Conserva ambas comparaciones antes de preparar el archivo y señala en cuál aparece la edición.

### Intermedia · transfiere

Prepara Papel y después añade «Lápiz» sin otro add; documenta qué compara cada consulta. **Aceptación:** Muestra las dos comparaciones tras editar por segunda vez, distinguiendo el contenido seleccionado del cambio que sigue fuera.

### Difícil · decide

Decide qué registrar si solo Papel está aprobado; comprueba el historial y el estado después. **Aceptación:** Muestra el contenido del registro nuevo y el estado posterior; justifica que solo se registró la tarea autorizada.

**Diagnóstico:** Si una comparación sale vacía, mira el estado y revisa la otra antes de concluir que perdiste el cambio.

[Pistas graduales](../practicas/02-pistas-3-0.md) · [Rectifica tu solución](../practicas/02-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Agrega «Pegamento» a lista registrada sin preparar, predice diff y staged.
- 7 días: Prepara «Regla»; añade «Tijera» sin preparar; dibuja las tres versiones y las dos diferencias.
- 30 días: Parte de un commit limpio con «Materiales» en tareas.txt. En el editor añade «Libro» y prepara el archivo; después añade «Goma» sin preparar de nuevo. La autorización cambia: solo «Goma» puede quedar pendiente para revisión, «Libro» sí se registra. Conserva el contenido del nuevo commit y la diferencia restante. Luego diagnostica qué pasaría si alguien ejecuta add otra vez antes del commit; no lo hagas sobre tu resultado válido.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 01–03](../EVALUACION-ACUMULATIVA.md#tramo-01-03). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 03](03-ignora-archivos-generados.md).
