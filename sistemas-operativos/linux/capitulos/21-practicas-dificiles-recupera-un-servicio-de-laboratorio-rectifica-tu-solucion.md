# 21 · Rectifica tu solución

[Volver al ejercicio](21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md) · [Pistas](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-pistas.md)

## A · Laboratorio guiado

Esta parte **enseña la reparación conocida**, no es la evaluación C. En una VM desechable con instantánea, usa nombres nuevos: detente si ya existe `~/eps-aula21` o `~/.config/systemd/user/eps-aula21.service`; comprueba que el puerto local 8765 está libre y que Python 3 está en `/usr/bin/python3`. Crea `~/eps-aula21/web` y `~/eps-aula21/referencia` y guarda el mismo texto «Aula 21 lista» en `web/index.html` y en `referencia/index.html`. La referencia se queda fuera de lo servido. Crea `~/.config/systemd/user` si falta y dentro guarda `eps-aula21.service`:

```ini
[Unit]
Description=Servidor del aula de práctica

[Service]
WorkingDirectory=%h/eps-aula21/no-existe
ExecStart=/usr/bin/python3 -u -m http.server 8765 --bind 127.0.0.1

[Install]
WantedBy=default.target
```

`[Unit]` identifica la unidad, `[Service]` describe cómo iniciar el proceso y `[Install]` describe su activación. `%h` representa el directorio de usuario. `-u` pide salida Python sin búfer, `-m` ejecuta el módulo, `--bind` fija la dirección. Al ser local, solo se atienden conexiones de esta VM. Carga la unidad con `systemctl --user daemon-reload`. Intenta `systemctl --user start eps-aula21.service`. Consulta estado y diario. Espera un error vinculado al directorio de trabajo, con código de salida CHDIR en systemd cuando corresponda. Comprueba que no existe. Corrige solo `no-existe` por `web`, recarga la configuración y ejecuta `systemctl --user enable --now eps-aula21.service`. `enable` crea la habilitación para sesiones futuras y `--now` inicia ahora. No confundir estar habilitado con estar activo. Si tarda en responder, revisa el estado antes de repetir.

```bash
cat /proc/sys/kernel/random/boot_id
systemctl --user is-enabled eps-aula21.service
systemctl --user is-active eps-aula21.service
curl -fsS http://127.0.0.1:8765/ -o "$HOME/eps-aula21/respuesta.html" &&
  cmp "$HOME/eps-aula21/referencia/index.html" "$HOME/eps-aula21/respuesta.html"
```

La barra `/` final en la dirección pide la raíz de la página; `&&` ejecuta la comparación solo si curl sale con éxito. Registra el estado de salida y conserva la referencia.

## B · Comprobación de persistencia

Repite el bloque anterior tras reiniciar **solo la VM** e iniciar sesión. El modelo de registro tiene dos columnas: ID A/ID B (distintos, sin publicar valores), unidad activa, escucha 127.0.0.1:8765, HTTP correcto y cmp=0 en ambas. Si A=B, la prueba no demuestra nuevo arranque aunque los bytes coincidan. Si el estado era activo y la segunda respuesta difiere, no se considera persistencia correcta. Comprueba que el identificador cambió; consulta `journalctl --user -b -u eps-aula21.service`: `-b` limita al arranque actual. La coincidencia de bytes bajo ambos arranques es una prueba más fuerte que el estado del servicio. Al terminar A y B, `systemctl --user disable --now eps-aula21.service` retira la activación y detiene exclusivamente esta unidad.

<details><summary>C · Preparación reservada a quien administra el laboratorio (contiene la causa)</summary>

No mostrar al estudiante. Usa una VM distinta descartable, recién preparada, con instantánea, systemd de usuario, curl y Python 3. No instales software ni uses sistemas reales. Detente si existen `~/eps-aula21-eval`, `~/.config/systemd/user/eps-aula21-eval.service`, si `/usr/bin/python3` no existe o el puerto local 8766 no está libre. Comprueba que no hay otra escucha en ese puerto con `ss -ltn` y que el servicio guiado ya está detenido.

Crea tres carpetas bajo `~/eps-aula21-eval`: `web`, `referencia` y `borrador`. Crea `index.html` en las tres; las dos primeras contienen exactamente «Entrega de aula aprobada» y la tercera «Borrador sin aprobar» (ambas cadenas ficticias). No crees enlaces a otros archivos. En `~/.config/systemd/user` crea únicamente la nueva unidad:

```ini
[Unit]
Description=Evaluación del servicio local

[Service]
WorkingDirectory=%h/eps-aula21-eval/web
ExecStart=/usr/bin/python3 -u -m http.server 8766 --bind 127.0.0.1

[Install]
WantedBy=default.target
```

Elige **privadamente una sola variante** antes de entregarla:

- Variante 1: cambia exclusivamente la ruta del ejecutable de `ExecStart` a `/usr/bin/python3-inexistente-eps21`, tras comprobar que no existe. No cambies otros parámetros. Espera fallo de ejecución (systemd puede indicar 203/EXEC).
- Variante 2: cambia exclusivamente `WorkingDirectory` a `%h/eps-aula21-eval/borrador`. El servicio puede estar activo y responder con bytes distintos a la referencia.

Guarda la variante elegida fuera de la VM entregada. Recarga e intenta habilitar e iniciar solo la unidad de evaluación. Comprueba de forma privada el síntoma esperado y **no la repares**. No muestres capturas de esta preparación ni de las pruebas del instructor. Entrega al alumno solo la VM y el enunciado C; no le comuniques cuál de las dos causas tiene. Si no se confirma el síntoma, no entregues la evaluación. Si no hay instructor o evaluación previamente preparada, C queda pendiente; no presentes haber leído esta preparación como diagnóstico independiente.

</details>

<details><summary>C · Resultados y rectificación (abrir después de entregar)</summary>

Un informe válido distingue estas alternativas:

- En la variante 1, un mensaje de fallo al ejecutar el proceso no demuestra por sí solo que la ruta sea inexistente. Comprueba la ruta indicada en la unidad y si el ejecutable está realmente disponible, y descarta que falle la escucha simplemente por falta de inicio. La corrección mínima es restaurar `/usr/bin/python3` en esa unidad.
- En la variante 2, el estado activo y la respuesta HTTP no certifican los datos. Comprueba la comparación, el directorio configurado y el contenido de los archivos de práctica. La corrección mínima es usar el directorio `web`, no modificar el archivo de referencia ni reemplazar la página incorrecta para ocultar el diagnóstico.

Antes de editar, conserva una copia con nombre nuevo de la unidad del laboratorio. Después de la corrección recarga con `systemctl --user daemon-reload` y reinicia únicamente `eps-aula21-eval.service`; comprueba si sigue habilitada. Si no está habilitada, habilítala (solo esta unidad) para la persistencia solicitada. Comprueba:

```bash
cat /proc/sys/kernel/random/boot_id
systemctl --user is-enabled eps-aula21-eval.service
systemctl --user is-active eps-aula21-eval.service
ss -ltn
curl -fsS http://127.0.0.1:8766/ -o "$HOME/eps-aula21-eval/respuesta.html" &&
  cmp "$HOME/eps-aula21-eval/referencia/index.html" "$HOME/eps-aula21-eval/respuesta.html"
```

Se espera unidad habilitada y activa, escucha restringida a 127.0.0.1:8766, respuesta correcta y comparación sin diferencias. Verifica el código de salida de la comparación. Tras reiniciar la VM e iniciar sesión, repite todo y consulta el diario del arranque con `journalctl --user -b -u eps-aula21-eval.service`. Guarda la cronología; no declares persistencia si no se ejecutó el segundo arranque. Cierra la actividad deteniendo y deshabilitando exclusivamente esta unidad de evaluación o conserva la VM desechable apagada. No borres otros archivos ni cambies servicios reales.

Una explicación distinta es aceptable si aporta una evidencia equivalente y preserva el alcance. Compara tu entrega con la rúbrica del enunciado; si una hipótesis no tenía prueba, vuelve al capítulo 17; si la cronología o persistencia quedaron incompletas, al 18. Registra qué ayudas utilizaste y vuelve a intentarlo con otra variante escogida por el instructor.

</details>

**Validación:** contraste con documentación oficial de systemd y Python. La ejecución de los nuevos escenarios y la evaluación con estudiantes reales permanecen pendientes.

## A2 · Contrasta la ficha independiente

Activo demuestra un estado reconocido por el gestor; una respuesta HTTP demuestra que un proceso respondió; contenido distinto indica que los bytes no coinciden con la referencia. Ninguna observación aislada acredita recuperación. Una lectura del archivo de referencia y comparación de los bytes recibidos permite contrastar el objetivo sin tocar el servicio. No se conoce todavía la causa; conserva esa limitación.

## C-D · Rectificación documental

<details><summary>D1 · Razonamiento y comprobación prevista</summary>

Hay fallo de inicio y conexión rechazada. Una hipótesis era que el puerto no es el previsto; otra, que el proceso no se inició. La ausencia de escucha en 8766 por sí sola no distingue ambas alternativas. El diario 203/EXEC y la ruta inexistente en el inventario, junto con la disponibilidad de python3, sí apoyan un ejecutable incorrecto. El directorio web y la referencia coinciden, pero aún no se sirvió nada. El ajuste mínimo previsto es corregir exclusivamente el ejecutable de la unidad de práctica, conservando una copia de la configuración. No ampliar escucha ni modificar archivos. La verificación requeriría respuesta HTTP 200, escucha en 127.0.0.1:8766, bytes iguales y un segundo arranque distinto. El expediente no contiene esas observaciones: permanecen pendientes.

</details>

<details><summary>D2 · Razonamiento y comprobación prevista</summary>

La escucha local, el estado activo y HTTP 200 descartan que no se iniciara el servicio en ese instante. Una hipótesis era contenido equivocado en web; otra, origen de contenido incorrecto. La ficha muestra que web y referencia coinciden, mientras WorkingDirectory apunta a borrador y su texto coincide con lo recibido. Esa evidencia apoya corregir la ruta de trabajo, no reescribir la referencia. La corrección prevista conserva ejecutable y puerto. Tras aplicar en VM autorizada habría que verificar estado, escucha, HTTP, bytes y nuevo arranque. No se ha realizado ninguna de esas acciones; diagnóstico documental únicamente.

</details>
