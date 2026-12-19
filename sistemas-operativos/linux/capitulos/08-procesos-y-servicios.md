# 08 · Distingue un proceso de un servicio

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-permisos-de-un-archivo.md)

## Antes de seguir

Abre dos ventanas de un mismo programa: hay un programa instalado, pero puede haber dos **procesos** en ejecución, cada uno con su propio número o **PID**. Un **servicio** es una tarea administrada; puede usar uno o varios procesos. `ps` te ayuda a identificar un proceso concreto y `systemctl` muestra el estado de la unidad del servicio. Piensa qué respondería cada herramienta si ves dos terminales abiertas.

**Antes de empezar:** Usa la terminal de Ubuntu en la VM. El 07 ya mostró la diferencia entre observar y cambiar. Consulta: [04](04-instala-linux-en-una-maquina-virtual.md), [06](06-archivos-y-actualizaciones.md).

**Meta:** Identificar tu terminal y consultar un servicio habitual de Ubuntu sin detener, reiniciar ni instalar nada. **Tiempo estimado:** 10 minutos.

## 1. Identifica el proceso de tu terminal

**¿Por qué?** Un programa instalado no es lo mismo que una instancia en ejecución. Si abres dos terminales, sus intérpretes pueden tener números distintos.

**¿Para qué?** Para saber qué se está ejecutando y reconocer un PID, el identificador de un proceso.

**¿Cómo?** En la VM, abre la terminal y ejecuta el primer bloque. El intérprete de comandos sustituye `$$` por su PID; `ps` muestra ese proceso, su PID padre (`PPID`) y su nombre (`COMMAND`). Puedes abrir otra ventana de terminal y comparar la salida. No copies números del dibujo: son de ejemplo.

```bash
ps -p "$$" -o pid,ppid,comm
```

**¿Cuándo usarlo?** Cuando quieres distinguir dos instancias o explicar qué proceso estabas observando.

![Maqueta: Una terminal; PID 2417; Intérprete en ejecución; Otra terminal; PID 2473; Mismo programa, otra instancia.](../assets/08-1-procesos-y-servicios.svg)

## 2. Consulta el estado de un servicio

**¿Por qué?** Un servicio es una unidad que el sistema administra. Puede tener uno o varios procesos, o haber terminado una tarea; el estado no equivale siempre a un PID.

**¿Para qué?** Para distinguir una unidad activa de una inactiva sin modificar el sistema.

**¿Cómo?** En Ubuntu de la VM, ejecuta el bloque para mirar `systemd-journald.service`, el servicio que recoge mensajes del sistema. En `status`, busca la línea **Active** y, si se muestra, **Main PID**. `is-active` resume el estado; un resultado que no sea `active` no te autoriza a reiniciar nada. Si la unidad no existe o la VM no usa systemd, anótalo y no instales otro servicio. No pegues registros completos en sitios públicos.

```bash
systemctl --no-pager status systemd-journald.service
systemctl is-active systemd-journald.service
```

**¿Cuándo usarlo?** Al comenzar a diagnosticar por qué una tarea parece detenida; primero observa y anota, luego decide.

![Maqueta: systemctl status; Active: active (running); Main PID si está disponible; systemctl is-active; active; Resumen, no una reparación.](../assets/08-2-procesos-y-servicios.svg)

**Aplica la idea:** si dos terminales tienen números distintos, escribe cuál sería la pregunta para `ps` y cuál para `systemctl`. No uses el resultado de la segunda consulta para identificar la primera terminal.

**Comprueba:** Anota el PID de tu sesión y el estado observado del servicio. Explica por qué lo primero identifica un proceso y lo segundo describe una unidad administrada. No cambiaste ningún estado.

[systemd: manual de systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [Manual de ps](https://manpages.debian.org/trixie/procps/ps.1.en.html)

[Siguiente: capítulo 09 →](09-lee-registros.md)
