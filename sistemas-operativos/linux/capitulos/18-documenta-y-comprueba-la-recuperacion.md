# 18 · Documenta el incidente y comprueba la recuperación

[Anterior](17-aisla-la-causa-de-un-servicio-local.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](19-practicas-faciles-reconoce-y-revisa-tu-entorno.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **causa conocida, unidad y verificación** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`WorkingDirectory` fija carpeta de inicio; `enable` prepara inicio posterior de sesión; el ID de arranque distingue reinicios.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Reinicio permitido solo en VM aislada, nunca anfitrión.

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

## Comprueba tu autonomía

**Datos para las actividades:** Maqueta incidente: antes diario indica carpeta de trabajo no encontrada; después corrección acotada, respuesta coincide. Arranque A=ID de ejemplo A1; B=B2, sin datos reales. Variante sin permiso para reiniciar.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Redacta un antes/después de una causa conocida sin afirmar que el servicio persiste. | Registro de una causa conocida con evidencia anterior y posterior, dejando persistencia sin confirmar hasta probar. |
| Intermedia · transfiere | Predice qué comprobar en sesión nueva si la anterior respondía, guarda dos IDs de arranque privados. | Dos identificadores de arranque en registro privado o pendiente justificado; decisión previa sobre qué consultar después de reiniciar. |
| Difícil · decide | Completa una bitácora con causa, evidencia anterior/posterior y límite si no pudiste reiniciar. | Bitácora con causa, cambio mínimo, comparación de respuesta, prueba de nuevo arranque y alcance no comprobado. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-18) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-18).

**Recuperación activa:**

- **24 horas:** Tras corregir una carpeta se restablece respuesta, pero mismo ID de arranque. Explica qué conclusión sería prematura y por qué.
- **7 días (repaso individual):** Antes unidad fallida con error de carpeta; después HTTP coincide, pero ID de arranque A1 no cambia. Tras reinicio autorizado en VM aparece B2, enabled/active y respuesta esperada. Clasifica fase y límites de evidencia.
- **30 días (repaso individual):** Informe muestra HTTP correcto y estado activo sin ID de arranque; se pide acreditar persistencia tras sesión, pero no hay permiso para reiniciar. Diseña entrega honesta: causa/cambio, prueba actual, estado pendiente y condición de cierre posterior.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-18).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](19-practicas-faciles-reconoce-y-revisa-tu-entorno.md).
