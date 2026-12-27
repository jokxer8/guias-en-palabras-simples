# 08 · Distingue un proceso de un servicio

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-permisos-de-un-archivo.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **usuario y permisos** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`-p` selecciona PID; `-o` elige columnas; `--no-pager` no abre visor; `is-active` resume estado de unidad.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No reiniciar servicios ni publicar datos de registros.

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

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Sesiones ficticias: bash PID 410 PPID 120 y bash PID 512 PPID 300. Unidad aula.service: status active (running), is-active active; no se probó la respuesta del aula.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Con dos sesiones de ejemplo, distingue PID y PPID antes de ejecutar `ps`. | Dos registros PID/PPID de ejemplo, con una frase sobre qué identifica cada columna. |
| Intermedia · transfiere | Consulta una unidad permitida y compara la lectura extensa con `is-active`, sin cambios. | Ficha de la misma unidad con estado detallado y resumido, o evidencia de que la consulta no está disponible. |
| Difícil · decide | Una unidad aparece activa pero no sabes si entrega datos: formula dos preguntas separadas y anota qué aún no se sabe. | Dos preguntas distintas sobre estado y funcionalidad, con consulta de solo lectura para cada una y estado final intacto. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-08) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-08).

**Recuperación activa:**

- **24 horas:** Un proceso tiene PID 900 y unidad activa. Qué falta para comprobar que una página local contiene el texto esperado?
- **7 días (repaso individual):** Maqueta: dos ventanas bash con PID 125 y 231; diario-aula.service informa active y Main PID 500. Elige consultas del capítulo para comprobar cada dato y dibuja qué corresponde a proceso y unidad.
- **30 días (repaso individual):** Programa instalado, aula.service inactive, otra ventana del programa posee PID 870. Una persona concluye que hay que reiniciar el servicio. Distingue programa, instancias y unidad e indica qué observación faltaría antes de decidir.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-08).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](09-lee-registros.md).
