# 11 · Rectifica tu solución

[Volver a los ejercicios](11-practicas-faciles-reconoce-que-guardo-git.md) · [Pistas](11-practicas-faciles-reconoce-que-guardo-git-pistas.md)

`MM lista.txt` indica cambios tanto preparados como sin preparar; `!! ruido.log` aparece por estar ignorado. El diff preparado cambia de 2 a 3 libretas y el no preparado va de 3 a 4. La etiqueta y la rama `consulta` siguen en el registro de 2 libretas. La primera columna de `ls-remote` coincide con `rev-parse main`.


```bash
lab=$(mktemp -d)
mkdir -p "$lab"
git init -q -b main "$lab/trabajo"
git init -q --bare -b main "$lab/remoto.git"
cd "$lab/trabajo" || exit 1
git config --local user.name 'Cuenta de práctica'
git config --local user.email 'practica@example.invalid'
printf '2 libretas\n' >lista.txt
printf '*.log\n' >.gitignore
git add lista.txt .gitignore
git commit -qm 'Inicia la lista'
git tag inicio
git branch consulta
git remote add origin "$lab/remoto.git"
git push -qu origin main
printf '3 libretas\n' >lista.txt
git add lista.txt
printf '4 libretas\n' >lista.txt
printf 'ruido\n' >ruido.log
git status --short --ignored
git diff --cached
git diff
git show inicio:lista.txt
git branch --list consulta
git rev-parse main
git ls-remote origin refs/heads/main
```

**Evidencia mínima:** Nombra qué versión vería alguien que revise lo preparado y cuál no saldría en el próximo registro. Muestra la línea registrada en `inicio` sin cambiar de rama. El remoto apunta al mismo identificador que tu `main`, no incluye cambios sin registrar.
