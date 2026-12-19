# 18 · Documenta el incidente y comprueba la recuperación

[Anterior](17-aisla-la-causa-de-un-servicio-local.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](19-practicas-faciles-reconoce-y-revisa-tu-entorno.md)

## Antes de seguir

Del capítulo 17 ya traes una causa concreta: la unidad apunta a una carpeta inexistente. `WorkingDirectory` fija dónde empieza el programa; `daemon-reload` hace que el gestor lea la corrección y `enable` deja configurado el inicio con la sesión de usuario. Antes de reiniciar, explica por qué ver el mensaje en este momento no basta para probar que aparecerá al volver a entrar.

Sabes por qué se cayó el servicio del aula. Ahora necesitas demostrar que volvió a funcionar y que la corrección se conserva al reiniciar la VM.

## ¿Por qué?
El servicio podría funcionar una vez después de corregirlo y no levantarse en la siguiente sesión. Una buena bitácora distingue esas dos pruebas.

## ¿Para qué?
Una **evidencia** es algo que otra persona puede volver a comprobar: un estado, la respuesta esperada y, en este caso, el identificador de arranque antes y después de reiniciar.

## ¿Cómo?

![ANTES: No conecta; CAMBIO: Directorio correcto; DESPUÉS: Responde; OTRO ARRANQUE: Responde de nuevo](../assets/18-esquema.svg)

```text
Antes              Cambio único              Después         Tras reinicio
No hay respuesta → Directorio correcto → Mensaje esperado → Mensaje de nuevo
                       ↘ si falla: conservar las salidas y volver al diagnóstico
```

1. Continúa en la VM del 17. Copia el archivo de la unidad a tu carpeta de práctica con `cp -n "$HOME/.config/systemd/user/eps-guia-http-aula.service" "$HOME/eps-http-aula/unidad-antes.txt"`. Revisa la copia antes de editar. Cambia **solo** la línea a `WorkingDirectory=%h/eps-http-aula`. No alteres el puerto ni la dirección de escucha.
2. Recarga la definición e inicia el servicio. Exactamente primero comprueba que responde, luego habilítalo para el inicio de tu sesión.

```bash
systemctl --user daemon-reload &&
systemctl --user start eps-guia-http-aula.service &&
systemctl --user is-active eps-guia-http-aula.service &&
curl --noproxy '*' --max-time 3 -fsS http://127.0.0.1:18080/ &&
systemctl --user enable eps-guia-http-aula.service &&
cat /proc/sys/kernel/random/boot_id
```

3. Anota el identificador de arranque. Reinicia únicamente la VM desde su menú después de guardar tu trabajo, vuelve a entrar con el mismo usuario y **sin iniciar el servicio a mano**, ejecuta:

```bash
cat /proc/sys/kernel/random/boot_id
systemctl --user is-enabled eps-guia-http-aula.service
systemctl --user is-active eps-guia-http-aula.service
curl --noproxy '*' --max-time 3 -fsS http://127.0.0.1:18080/
```

4. Registra fecha, síntoma, causa, línea corregida, respuesta de antes/después y resultado tras la nueva sesión. Ejemplo de bitácora: «No conectaba → directorio inexistente → ruta corregida → recibí “Aula Linux: disponible” → verificado en un arranque nuevo tras entrar». Usa esa última frase solo si lo comprobaste.

## ¿Cuándo usarlo?
Al cerrar una incidencia repetible o cuando necesites entregar a alguien el diagnóstico y la prueba de recuperación.

## Comprueba el resultado
El identificador de arranque cambió, la unidad aparece `enabled` y `active` y se lee `Aula Linux: disponible`. Esto demuestra recuperación tras iniciar sesión, no que el servicio de usuario arranque antes del inicio de sesión. Si no reiniciaste, marca esa comprobación como pendiente.

## Un paso más
Una vez registrada la evidencia, `systemctl --user disable --now eps-guia-http-aula.service` detiene y deshabilita únicamente el servicio de práctica. Conserva tu bitácora; no necesitas cambios de administrador ni de red.

**Fuente:** [systemctl: manual oficial](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html).
