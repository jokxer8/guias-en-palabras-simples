# 05 · Integra una rama y comprueba qué llegó

[Anterior](04-crea-una-rama-local.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](06-revierte-un-cambio-ya-registrado.md)

Tienes un cambio en otra rama. Ahora quieres incorporarlo a la lista principal sin perder los registros anteriores.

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
git config user.name 'Guía de práctica'
git config user.email 'practica@example.invalid'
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

## Comprueba el resultado

La rama actual dice `principal`, la lista tiene Lápiz y Cuaderno, y el historial conserva ambos registros.

## Un paso más

`--ff-only` solo adelanta la rama cuando no hay divergencia. Si falla, mira el historial de ambas ramas; no fuerces la operación.

**Referencia:** [documentación oficial](https://git-scm.com/docs/git-merge).

**Verificación editorial:** práctica reproducida con datos desechables.
