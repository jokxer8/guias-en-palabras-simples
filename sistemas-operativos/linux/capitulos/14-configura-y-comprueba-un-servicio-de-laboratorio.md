# 14 · Configura y comprueba un servicio de laboratorio

[Anterior](13-gestiona-usuarios-y-permisos-compartidos.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](15-programa-y-verifica-un-respaldo-pequeno.md)

## Antes de seguir

Recupera la distinción del capítulo 08: una **unidad** dice a systemd qué ejecutar, y el **registro** conserva lo que pasó. `ExecStart` apunta a una orden que escribe una frase y termina; `daemon-reload` hace que el gestor lea la nueva definición. Si una tarea termina sin error, predice qué deberías buscar además de `ActiveState` para comprobarla.

Quieres comprobar que Linux puede ejecutar una tarea definida sin dejar ningún servidor abierto en la red.

## ¿Por qué?

Una tarea iniciada por el gestor de servicios deja un resultado que puedes consultar aunque ya haya terminado.

## ¿Para qué?

Una unidad de systemd describe qué se ejecuta. Con `Type=oneshot`, el trabajo termina y no necesita quedarse activo.

## ¿Cómo?

```text
Unidad de usuario → imprime «Prueba completada» → termina → queda el registro. Sin puertos.
```

En una VM Debian o Ubuntu con sesión gráfica o de terminal y `systemd --user` disponible, comprueba primero `systemctl --user list-units --no-pager`. Si devuelve un error de conexión, no cambies servicios del sistema para continuar. No uses `sudo`.

```bash
mkdir -p ~/.config/systemd/user
(
  set -C
  cat > ~/.config/systemd/user/eps-saludo-practica.service <<'EOF'
[Unit]
Description=Saludo temporal de práctica

[Service]
Type=oneshot
ExecStart=/usr/bin/printf 'Prueba completada\n'
EOF
) && systemctl --user daemon-reload && systemctl --user start eps-saludo-practica.service
```

Si indica que el archivo ya existe, no lo uses ni lo borres. Si tu unidad se creó e inició correctamente:

```bash
systemctl --user show eps-saludo-practica.service -p Result -p ActiveState
journalctl --user-unit=eps-saludo-practica.service -n 10 --no-pager
```

Para revertir solo el archivo que creaste, retíralo y recarga el gestor:

```bash
rm -- ~/.config/systemd/user/eps-saludo-practica.service
systemctl --user daemon-reload
```

## ¿Cuándo usarlo?

Cuando quieres ensayar inicio, registro y retirada de una tarea local corta.

## Comprueba el resultado

El resultado dice `success`, el estado habitual al terminar es `inactive` y el registro muestra `Prueba completada`. Si no hay acceso al diario, anótalo como no comprobado.

## Un paso más

`inactive` no significa fallo en una tarea de una sola ejecución. Comprueba `Result` y el registro antes de empezar a cambiar configuraciones.

**Referencia:** [documentación oficial](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html).

**Verificación editorial:** bloques revisados; práctica completa pendiente de reproducir en una máquina virtual.
