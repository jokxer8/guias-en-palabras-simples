# 09 · Lee los registros antes de diagnosticar

[← Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

En el capítulo 08 viste el estado actual de un servicio. Ahora leerás su **diario**, un conjunto de mensajes con hora. `systemctl is-active` responde cómo está la unidad ahora; `journalctl` muestra mensajes que dejó durante el arranque. Antes de consultar, piensa si una anotación de hace diez minutos permite saber cómo está el servicio ahora.

**Antes de empezar:** [08: procesos y servicios](08-procesos-y-servicios.md).

**Meta:** Relacionar una entrada del diario con su unidad y arranque. **Tiempo estimado:** 10 minutos.

## 1. Consulta pocas entradas de una unidad

- **¿Por qué?** El estado te dice cómo aparece un servicio ahora; el registro contiene hechos anteriores con fecha.
- **¿Para qué?** Para encontrar un mensaje relevante sin volcar todo el historial.
- **¿Cómo?** En la VM, filtra el arranque actual y hasta cinco mensajes de `systemd-journald.service`. No necesitas reiniciar nada.
- **¿Cuándo usarlo?** Antes de atribuir un problema a un servicio que aparece activo, detenido o sin datos suficientes.

~~~bash
systemctl is-active systemd-journald.service
journalctl -b -u systemd-journald.service -n 5 --no-pager -o short-iso
~~~

`-b` limita al arranque actual, `-u` selecciona la unidad, `-n 5` acota la lectura y `-o short-iso` muestra una marca de tiempo en formato ISO. `--no-pager` devuelve el control a la terminal sin abrir un visor. Si practicas en un entorno sin systemd, usa la VM del capítulo 04: no instales servicios para forzar la prueba.

![Maqueta: estado y registro son distintos. Unidad seleccionada → Arranque actual → Últimas entradas → Hora + mensaje.](../assets/09-1-lee-registros.svg)

## 2. Registra lo observado, no lo que imaginas

- **¿Por qué?** Una advertencia histórica no prueba que siga habiendo un problema y la ausencia de entradas visibles no demuestra que todo esté bien.
- **¿Para qué?** Para escribir un diagnóstico que otra persona pueda comprobar.
- **¿Cómo?** Anota unidad, hora y un mensaje resumido. Marca explícitamente cuándo no hay entradas visibles o no tienes permisos.
- **¿Cuándo usarlo?** Cuando documentes un error o quieras compartir evidencia sin incluir datos privados.

**Ejemplo ficticio:** «10:15 · unidad de ejemplo · inició el servicio». Eso demuestra que apareció ese evento a esa hora; no dice si la aplicación respondió cinco minutos después. Para saberlo necesitarías otra comprobación. Copia solo un resumen: elimina nombres del equipo, usuarios, rutas, direcciones o cualquier dato sensible.

Si no ves entradas o aparecen avisos de acceso, anota qué ocurrió. Un administrador autorizado **de tu VM de prácticas** puede repetir exactamente la consulta con `sudo` si desea; no cambies permisos, grupos ni archivos de registros para continuar. También puedes hacer la lectura con el ejemplo.

![Maqueta: un registro no es un diagnóstico. Hora 10:15 → Mensaje observado → Hipótesis → Otra evidencia.](../assets/09-2-lee-registros.svg)

**Aplica la idea:** con un mensaje de las 10:15 y un servicio activo ahora, escribe dos observaciones y una afirmación que no puedes hacer todavía.

**Comprueba:** tu nota incluye unidad, hora (si fue visible), mensaje y límite. No reiniciaste ni cambiaste ningún servicio.

[systemd: manual de journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)

[← Capítulo 08](08-procesos-y-servicios.md) · [Volver al índice](../README.md)

[Siguiente: capítulo 10 →](10-instala-y-retira-un-paquete.md)
