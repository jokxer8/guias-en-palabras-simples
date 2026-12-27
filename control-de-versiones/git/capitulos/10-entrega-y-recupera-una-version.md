# 10 · Proyecto: entrega y recupera una versión de tu lista

[Anterior](09-resuelve-un-conflicto-de-texto.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](11-practicas-faciles-reconoce-que-guardo-git.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras etiqueta, historial y reversión.

`git tag` da nombre a registro; `git show etiqueta:ruta` muestra archivo de ese punto; `:` separa revisión y ruta; etiqueta no es rama.

`tag -a` crea etiqueta anotada, `-m` guarda su mensaje; `diff --exit-code` devuelve cero si no hay diferencias en la ruta comparada, no prueba que dos commits sean idénticos. `tag.gpgSign false` solo se usa en laboratorio desechable. `>` reemplaza únicamente lista ficticia; puedes realizar la edición manual en un editor.

**Predice antes de comprobar:** Predice qué contenido muestra etiqueta después de un cambio y una reversión.

Entregaste una lista de materiales. Después alguien cambió la cantidad por error. Necesitas saber qué se entregó y corregir el estado actual sin ocultar el error.

En el capítulo 06 deshiciste un cambio sin borrar su registro. Aquí además dejarás una referencia estable a la entrega: `git tag` le pone nombre a un registro; `git show etiqueta:archivo` lee el archivo desde ese punto, y `git diff` compara esa lectura con la versión actual.

## ¿Por qué?
La rama avanza con cada cambio. Si llamas «entrega» a lo que hay hoy en la rama, mañana ese nombre podría señalar otro contenido.

## ¿Para qué?
Una **etiqueta** pone nombre a un punto del historial. `show` permite recuperar su contenido para leerlo; `revert` crea un registro nuevo que deshace un cambio en la rama actual. Son tareas distintas.

## ¿Cómo?

![A · ENTREGA: 2 libretas; B · ERROR: 20 libretas; C · REVERSIÓN: 2 libretas; ETIQUETA: Sigue en A](../assets/10-esquema.svg)

```text
A · Lista aprobada ─── B · Cantidad errónea ─── C · Revierte B
↑                                             ↑
entrega-1 (etiqueta)                          main (rama)
```

Crea otro repositorio temporal, independiente del 09. No publiques la etiqueta.

```bash
laboratorio=$(mktemp -d) &&
cd "$laboratorio" &&
git init -b main &&
git config --local user.name "Guía Git" &&
git config --local user.email "guia@example.invalid" &&
git config --local commit.gpgsign false &&
git config --local tag.gpgSign false &&
printf '%s\n' '2 libretas' > lista.txt &&
git add lista.txt &&
git commit -m "Aprueba la lista" &&
git tag -a entrega-1 -m "Lista de materiales aprobada" &&
printf '%s\n' '20 libretas' > lista.txt &&
git commit -am "Registra una cantidad equivocada"
```

Antes de corregir, lee la lista entregada con `git show entrega-1:lista.txt` y compara con `git diff entrega-1 HEAD -- lista.txt`. Debe verse el cambio de 2 a 20. Solo en este laboratorio, donde el error es el último commit, ejecuta:

```bash
git revert --no-edit HEAD &&
git log -3 --oneline &&
git diff --exit-code entrega-1 HEAD -- lista.txt
```

## ¿Cuándo usarlo?
Marca entregas que otra persona deba poder identificar. Revierte si detectas un error ya registrado y necesitas preservar el historial compartido. En un proyecto real identifica el commit concreto: no des por hecho que el error sigue en `HEAD`.

**Ponlo a prueba:** Antes de revertir, predice qué cantidad debería mostrar `git show` en la etiqueta y cuál debería mostrar la versión actual. Si después coinciden, explica qué prueba usarías para comprobar si los registros son el mismo o si solo coincide el archivo.

## Comprueba el resultado
La comparación final no imprime diferencias y devuelve 0. El historial muestra tres commits, y `git show entrega-1:lista.txt` sigue diciendo `2 libretas`.

## Un paso más
Un resultado idéntico no significa que estés en el mismo commit. `git rev-parse entrega-1^{commit}` y `git rev-parse HEAD` identifican puntos distintos. No muevas una etiqueta compartida para disimular una corrección: marca una nueva entrega cuando corresponda.

**Fuentes:** [Etiquetas](https://git-scm.com/docs/git-tag) y [reversión](https://git-scm.com/docs/git-revert), documentación oficial de Git.

## Tres retos independientes

Archivo de práctica: plazas.txt. Etiqueta inicial inicio; usa v0.1 para la entrega ficticia. No envíes a servicios reales para demostrar esta tarea.

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Etiqueta versión con tres plazas y luego cambia a cuatro. **Aceptación:** Guarda el contenido asociado a la etiqueta y el contenido actual tras la edición, identificando ambas referencias.

### Intermedia · transfiere

Revierte un cambio después de etiquetar y conserva las salidas. **Aceptación:** Compara contenido e identificadores de la entrega y de la reversión; no deduzcas identidad por coincidencia de texto.

### Difícil · decide

Entrega etiqueta e identifica qué versión llegó al remoto ficticio; documenta qué no hace un envío normal de rama. **Aceptación:** Expón qué referencia remota corresponde a la etiqueta y cuál a la rama; indica cómo obtendrías cada evidencia sin suponer que se enviaron juntas.

**Diagnóstico:** Si etiqueta y rama tienen textos iguales, compara hashes antes de decir que son mismo registro.

[Pistas graduales](../practicas/10-pistas-3-0.md) · [Rectifica tu solución](../practicas/10-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Etiqueta versión de 5 plazas y registra 6 después; explica cuál muestra cada referencia.
- 7 días: Identifica revisión etiquetada antes de un error y nueva reversión; compara sus IDs y contenidos.
- 30 días: Tras enviar rama con nueva corrección, etiqueta local apunta a otro hash no enviado; explica qué comprobar antes de divulgar.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar etiqueta, lectura de versión histórica y entrega y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](07-conecta-tu-repositorio-con-un-remoto-privado.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 11](11-practicas-faciles-reconoce-que-guardo-git.md).
