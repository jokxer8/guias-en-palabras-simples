# 13 · Gestiona usuarios y permisos compartidos

[Anterior](12-entiende-la-red-de-tu-maquina-virtual.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](14-configura-y-comprueba-un-servicio-de-laboratorio.md)

## Antes de seguir

El capítulo 07 separaba lectura de escritura. Ahora imagina una puerta y una hoja: el permiso de paso permite llegar a la hoja; el de lectura permite ver su contenido. `getent` confirma si los nombres de práctica están libres, `chgrp` asigna el grupo y `chmod` fija los permisos. Antes de ejecutar, predice qué pasaría si la cuenta pudiera leer la hoja pero no atravesar la carpeta.

Una persona debe consultar un informe, pero no debería cambiarlo ni abrirlo desde cualquier cuenta.

## ¿Por qué?

Compartir con todo el sistema o dar acceso administrativo son soluciones más amplias de lo necesario.

## ¿Para qué?

Un grupo reúne cuentas que necesitan el mismo acceso. En una carpeta, el permiso de ejecución permite atravesarla; en un archivo de texto basta lectura para consultarlo.

## ¿Cómo?

```text
Cuenta lectora → grupo informes → puede abrir. Otras cuentas → no pueden entrar.
```

Hazlo solo en una **VM Debian o Ubuntu desechable**, con instantánea y acceso `sudo`. Si alguno de los dos primeros comandos muestra un registro, detente: esos nombres ya existen. No uses cuentas de personas reales.

```bash
getent passwd epslectora
getent group epsinformes
```

Si ambos están libres:

```bash
sudo groupadd epsinformes
sudo useradd -M -s /usr/sbin/nologin -G epsinformes epslectora
laboratorio=$(mktemp -d)
printf 'Informe de ejemplo\n' > "$laboratorio/informe.txt"
sudo chgrp epsinformes "$laboratorio" "$laboratorio/informe.txt"
chmod 0750 "$laboratorio"
chmod 0640 "$laboratorio/informe.txt"
sudo -u epslectora -- cat "$laboratorio/informe.txt"
sudo -u epslectora -- test -w "$laboratorio/informe.txt"
printf 'Estado de la prueba de escritura: %s\n' "$?"
sudo -u nobody -- cat "$laboratorio/informe.txt"
```

Al terminar, restaura la instantánea para retirar las cuentas y archivos de laboratorio.

## ¿Cuándo usarlo?

Cuando una cuenta de lectura necesita acceso a una carpeta concreta.

## Comprueba el resultado

La lectora obtiene el texto; la prueba de escritura devuelve `1` (no puede escribir); `nobody` recibe permiso denegado. Si estas salidas difieren, registra lo que pasó, no amplíes permisos.

## Un paso más

Un archivo `0640` puede seguir inaccesible si falta permiso de paso en una carpeta del recorrido. Comprueba la ruta antes de cambiar modos.

**Referencia:** [documentación oficial](https://manpages.debian.org/bookworm/passwd/groupadd.8.en.html).

**Verificación editorial:** bloques revisados; práctica completa pendiente de reproducir en una máquina virtual.
