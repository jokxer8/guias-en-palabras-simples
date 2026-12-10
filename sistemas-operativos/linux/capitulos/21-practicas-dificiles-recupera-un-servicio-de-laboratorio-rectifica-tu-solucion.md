# 21 · Rectifica tu solución

[Volver al ejercicio](21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md) · [Pistas](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-pistas.md)

En una VM con instantánea, usa nombres nuevos: detente si ya existe `~/eps-aula21` o `~/.config/systemd/user/eps-aula21.service`; comprueba que el puerto local 8765 está libre y que Python 3 está en `/usr/bin/python3`. Crea `~/eps-aula21/web` y `~/eps-aula21/referencia` y guarda el mismo texto «Aula 21 lista» en `web/index.html` y en `referencia/index.html`. La referencia se queda fuera de lo servido. Crea `~/.config/systemd/user` si falta y, dentro, guarda `eps-aula21.service`:

```ini
[Unit]
Description=Servidor del aula de práctica

[Service]
WorkingDirectory=%h/eps-aula21/no-existe
ExecStart=/usr/bin/python3 -u -m http.server 8765 --bind 127.0.0.1

[Install]
WantedBy=default.target
```

Carga la unidad con `systemctl --user daemon-reload`. Intenta `systemctl --user start eps-aula21.service`; consulta `systemctl --user status eps-aula21.service` y `journalctl --user -u eps-aula21.service -n 15 --no-pager`. Busca el error de directorio de trabajo. Corrige `no-existe` por `web`, recarga con `daemon-reload` y ejecuta `systemctl --user enable --now eps-aula21.service`. Si la respuesta tarda en estar disponible, consulta el estado antes de repetir la petición.

```bash
cat /proc/sys/kernel/random/boot_id
systemctl --user is-enabled eps-aula21.service
systemctl --user is-active eps-aula21.service
curl -fsS http://127.0.0.1:8765/ -o "$HOME/eps-aula21/respuesta.html" &&
  cmp "$HOME/eps-aula21/referencia/index.html" "$HOME/eps-aula21/respuesta.html"
```

Repite ese bloque tras reiniciar **la VM** e iniciar sesión; el identificador de arranque debe cambiar, y el contenido debe seguir coincidiendo. Consulta el diario del arranque actual con `journalctl --user -b -u eps-aula21.service`. Al terminar, `systemctl --user disable --now eps-aula21.service` retira la activación de la unidad de práctica.
