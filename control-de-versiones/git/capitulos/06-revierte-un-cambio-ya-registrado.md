# 06 · Revierte un cambio ya registrado

[Anterior](05-integra-una-rama-y-comprueba-que-llego.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](07-conecta-tu-repositorio-con-un-remoto-privado.md)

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
