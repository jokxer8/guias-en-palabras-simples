# 20 · Rectifica tu solución

[Volver a los ejercicios](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md) · [Pistas](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos-pistas.md)

Los permisos previstos son `2750` para el directorio y `0640` para el archivo. La cuenta propietaria tiene escritura; el grupo tiene lectura y puede atravesar el directorio. Comprueba con una segunda cuenta del grupo: `cat` debe funcionar y crear un archivo nuevo de prueba debe fallar. Antes de probar, verifica que la segunda cuenta puede atravesar los directorios superiores. No uses `chmod 777` ni cambies los permisos del directorio personal.

En el directorio compartido de prueba, el propietario asigna el grupo de laboratorio con `chgrp`, comprueba el dueño y aplica los permisos indicados. El siguiente bloque muestra **la copia y la restauración manuales**; para la variante programada conserva el archivo de prueba en esa misma carpeta y usa la unidad de abajo.

```bash
# Usa solo la carpeta nueva de práctica que creaste y autorizaste.
# Define carpeta como su ruta absoluta (con lectura.txt de ejemplo).
destino=$(mktemp -d) || exit 1
mkdir -- "$destino/restaurado"
tar -C "$carpeta" -cf "$destino/lectura.tar" lectura.txt
tar -xf "$destino/lectura.tar" -C "$destino/restaurado"
cmp -- "$carpeta/lectura.txt" "$destino/restaurado/lectura.txt"
```

### Variante programada con systemd de usuario

En la cuenta propietaria de la VM, crea `~/.config/systemd/user/eps-linux20.service` y `eps-linux20.timer` solo si los nombres no existen. En el servicio, sustituye `/RUTA/DE/PRACTICA` por la ruta absoluta real de la carpeta de laboratorio. Crea un directorio nuevo y privado para la prueba con `mkdir -m 700 -- "$HOME/eps-linux20"` y luego `mkdir -m 700 -- "$HOME/eps-linux20/copias"`. Si el primero ya existe, no lo reutilices: elige otro nombre y actualiza el destino en el servicio. Deja la copia manual y la programada con **nombres distintos** para comprobar el origen de cada archivo.

```ini
# eps-linux20.service
[Service]
Type=oneshot
ExecStart=/usr/bin/tar -C "/RUTA/DE/PRACTICA" -cf %h/eps-linux20/copias/lectura-programada.tar lectura.txt
```

```ini
# eps-linux20.timer
[Timer]
OnActiveSec=2min
AccuracySec=1s
Unit=eps-linux20.service
```

Recarga con `systemctl --user daemon-reload` y arranca solo el temporizador: `systemctl --user start eps-linux20.timer`. Espera y revisa `journalctl --user -u eps-linux20.service` y la fecha del archivo programado. Extrae ese archivo únicamente en una carpeta nueva para validar el resultado programado. Detén el temporizador al terminar con `systemctl --user stop eps-linux20.timer`. No se habilita un trabajo persistente.

**Evidencia mínima:** El propietario edita; la segunda cuenta puede leer y no escribir. Distingue temporizador activo de ejecución confirmada por su registro y su archivo. El archivo restaurado coincide y el original sigue intacto.
