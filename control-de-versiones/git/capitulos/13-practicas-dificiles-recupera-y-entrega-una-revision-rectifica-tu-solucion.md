# 13 · Rectifica tu solución

[Volver al ejercicio](13-practicas-dificiles-recupera-y-entrega-una-revision.md) · [Pistas](13-practicas-dificiles-recupera-y-entrega-una-revision-pistas.md)

En una terminal nueva, con Git instalado, crea tu repositorio de práctica:

```bash
lab=$(mktemp -d)
cd "$lab" || exit 1
git init -b main
git config user.name 'Laboratorio'
git config user.email 'laboratorio@example.invalid'
printf 'Horario: 9:00\n' > taller.txt
git add taller.txt && git commit -m 'Horario original'
git switch -c coordinacion
printf 'Horario: 10:00\n' > taller.txt
git commit -am 'Propuesta de coordinación'
git switch main
git switch -c logistica
printf 'Horario: 11:00\n' > taller.txt
git commit -am 'Propuesta de logística'
git switch main
git merge coordinacion
git merge logistica
```

La última orden debe detenerse por conflicto; comprueba `git status --short` antes de continuar. Si no aparece el conflicto esperado, revisa la preparación en vez de ejecutar la corrección a ciegas.

```bash
git status --short
printf 'Horario: 10:30\n' > taller.txt
git add taller.txt && git commit -m 'Acuerda horario final'
printf 'Horario: 00:00\n' > taller.txt
git commit -am 'Dato de prueba incorrecto'
git revert --no-edit HEAD
git tag -a taller-1 -m 'Entrega verificada del horario'
git show taller-1:taller.txt
git rev-parse 'taller-1^{commit}'
git log --graph --oneline --all
```

**Resultado:** `UU taller.txt` antes de resolver, 10:30 en `taller-1`, una integración con dos padres y un nuevo registro de reversión.
