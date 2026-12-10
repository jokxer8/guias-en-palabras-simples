# 12 · Rectifica tu solución

[Volver a los ejercicios](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado.md) · [Pistas](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado-pistas.md)

El gráfico contiene los registros «Amplía el aforo» y «Añade un punto de contacto». Ambas copias confirman el mismo identificador y devuelven `18 plazas` y `Aula 2`. Que los cambios coincidan no autoriza a forzar una rama remota.


```bash
lab=$(mktemp -d)
git init -q -b main "$lab/trabajo"
git init -q --bare -b main "$lab/remoto.git"
cd "$lab/trabajo" || exit 1
git config --local user.name 'Cuenta de práctica'
git config --local user.email 'practica@example.invalid'
printf '12 plazas\n' >aforo.txt
git add aforo.txt
git commit -qm 'Fija el aforo inicial'
git switch -qc aforo
printf '18 plazas\n' >aforo.txt
git commit -qam 'Amplía el aforo'
git switch -q main
git switch -qc contacto
printf 'Aula 2\n' >contacto.txt
git add contacto.txt
git commit -qm 'Añade un punto de contacto'
git switch -q main
git merge --no-ff -qm 'Integra el aforo' aforo
git merge --no-ff -qm 'Integra el contacto' contacto
git log --graph --oneline --all
git push -q "$lab/remoto.git" main
git clone -q "$lab/remoto.git" "$lab/lectura"
git rev-parse HEAD
git -C "$lab/lectura" rev-parse HEAD
cat "$lab/lectura/aforo.txt" "$lab/lectura/contacto.txt"
```

**Evidencia mínima:** Cada rama tiene su propio aporte y parte del mismo registro. La versión final dice `18 plazas` y contiene `Aula 2`; conserva ambos registros. Coinciden los identificadores y las dos líneas están presentes en la segunda copia.
