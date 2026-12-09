# 19 · Rectifica tu solución

[Volver a los ejercicios](19-practicas-faciles-reconoce-y-revisa-tu-entorno.md) · [Pistas](19-practicas-faciles-reconoce-y-revisa-tu-entorno-pistas.md)

El archivo de distribución suele mostrar el nombre de usuario final de la distribución en `PRETTY_NAME`; `uname -r` da la versión del núcleo. `command -v` solo comprueba si la orden se encuentra en tu PATH. `ls`, `ps`, `df` e interfaces contestan preguntas distintas. Anota «no consultable» si el registro o `ip` no están disponibles.


```bash
lab=$(mktemp -d)
cat /etc/os-release
uname -r
id -un
command -v bash
command -v ip || printf 'ip no disponible en PATH\n'
printf 'Laboratorio\n' > "$lab/nota.txt"
ls -l "$lab/nota.txt"
ps -p "$$" -o pid=,comm=
df -h -- "$lab"
if command -v ip >/dev/null; then ip -brief link; fi
if command -v journalctl >/dev/null; then
  journalctl --user -n 3 --no-pager
fi
```

**Evidencia mínima:** Distingue distribución de versión del núcleo y comando ausente de paquete no instalado. Tres observaciones separadas: permisos, proceso y capacidad. Si no hay herramientas, permisos o entradas, lo anotas sin declarar un fallo.
