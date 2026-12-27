# 09 · Lee los registros antes de diagnosticar

[← Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **proceso y unidad** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`-b` limita al arranque; `-u` selecciona unidad; `-n 5` limita mensajes; `-o short-iso` presenta fecha y hora.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Protege hora sensible, equipos y usuarios; consulta autorizada solo en VM.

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

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Fichas: 10:14 aula.service «activo», 09:50 aula.service «aviso», 10:03 copia.service «terminó». Cinco mensajes de lectura como máximo; si sin permiso, registra bloqueo.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Ordena tres mensajes ficticios por hora y señala la unidad. | Tres entradas ordenadas por hora con unidad marcada y distinción entre hechos y conjeturas. |
| Intermedia · transfiere | Consulta hasta cinco mensajes y registra hora, síntoma, límite; si no hay permisos, no cambies nada. | Hasta cinco entradas registradas con hora, unidad, mensaje resumido y límite de permisos. |
| Difícil · decide | Un aviso antiguo y estado activo actual: plantea hipótesis y una evidencia adicional, sin diagnosticar por el aviso aislado. | Explica la relación entre evento pasado y estado actual y propone otra comprobación; no transforma aviso en causa confirmada. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-09) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-09).

**Recuperación activa:**

- **24 horas:** 11:05 un aviso y 11:30 estado activo: registra dos hipótesis y una consulta que distinguiría estado de resultado.
- **7 días (repaso individual):** Diario A: 08:00 «se inició» y 08:05 «advertencia»; a las 09:00 estado active. Unidad B no permite leer diario. Escribe nota por unidad separando hora, mensaje, estado presente y acceso; indica consulta filtrada.
- **30 días (repaso individual):** Un informe combina aviso del arranque anterior a las 17:00 con unidad activa hoy a las 10:00 y concluye «la advertencia continúa». Diseña dos observaciones para comprobar hipótesis, sin reiniciar ni publicar datos privados.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-09).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](10-instala-y-retira-un-paquete.md).
