# 10 · Proyecto: entrega y recupera una versión de tu lista

[Anterior](09-resuelve-un-conflicto-de-texto.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](11-practicas-faciles-reconoce-que-guardo-git.md)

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
