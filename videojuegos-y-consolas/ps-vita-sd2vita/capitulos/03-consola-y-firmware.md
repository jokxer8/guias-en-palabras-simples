# 03 · Identifica el punto de partida

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **requisitos y respaldo** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Firmware es software del sistema; modelo PCH identifica familia de consola; origen funcional no se altera.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

**Antes de empezar:** Si tienes una instalación funcional, empieza con la original puesta. No la restablezcas. Consulta: [02](02-requisitos.md).

![Modelo → Versión → Estado actual](../assets/03-consola-y-firmware.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Una pantalla sin iconos no demuestra que haya cambiado el firmware.
- **¿Para qué?** No confundir una consola de fábrica con una instalación que ya funciona.
- **¿Cómo?** Anota modelo, versión del sistema, tarjeta original y controlador.
- **¿Cuándo usarlo?** Cuando faltan aplicaciones o no sabes qué hay instalado.

## Consola de fábrica o ya preparada

1. Lee el modelo PCH en la carcasa. En **Ajustes → Sistema → Información del sistema**, anota la versión del software.
2. Arranca con la tarjeta que funcionaba. Si faltaron VitaShell o VitaDeploy al cambiarla, apaga, reinstala la original y vuelve a comprobar. Un icono ausente por sí solo no indica que el sistema haya perdido la modificación.
3. Comprueba en **Ajustes → Dispositivos → Dispositivos de almacenamiento** si aparece YAMT y cómo están asignadas las unidades. El autor de [YAMT](https://github.com/SKGleba/yamt-vita) documenta compatibilidad con 3.60 y 3.65 con Ensō.
4. Si ya funciona con SD2Vita, conserva el entorno y pasa al capítulo 04. No actualices, restablezcas ni cambies el controlador para solucionar un problema que solo aparece con la nueva tarjeta.

En equipos de fábrica, el cambio físico de tarjeta no habilita SD2Vita. HENkaku y Ensō se citan para que puedas reconocer los nombres del entorno existente; esta guía no ejecuta ni enseña a aplicar la modificación inicial del firmware. El flujo de migración empieza cuando ya tienes una consola con almacenamiento alternativo funcional. Si la consola está de fábrica o no estás seguro de su estado, consulta [qué comprobar antes de cambiarla](12-antes-de-cambiar-la-consola.md).

## Comprueba que lo entendiste

Anota modelo, versión del sistema, tarjeta original y controlador. Si algo no coincide, anota el punto exacto antes de pasar al siguiente paso.

[← Anterior: 02](02-requisitos.md) · [Siguiente: 04 →](04-almacenamiento.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Ficha A PCH-1000, versión declarada 3.65, estado no anotado; B mismo firmware anotado antes/después, icono ausente solo en nueva; C versión anotada distinta, sin historial adicional.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica una ficha ficticia con modelo y versión conocidos. | Ficha con campos modelo, versión y estado de preparación, sin deducir datos ausentes. |
| Intermedia · transfiere | Distingue un icono ausente en tarjeta nueva de cambio de firmware confirmado. | Dos situaciones comparadas e identificación de qué observación confirma o no cambios en software del sistema. |
| Difícil · decide | Redacta qué datos faltan antes de elegir ruta para consola sin historial. | Lista de datos mínimos pendientes y condición de parada para una consola sin historial confirmado. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-03) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-03).

**Recuperación activa:**

- **24 horas:** Una ficha indica PCH-2000 y versión 3.65 sin dato de tarjeta. Qué afirma y qué no afirma?
- **7 días:** Aplica y combina. Ficha A: PCH-1000, versión 3.73 antes/después, icono ausente solo en tarjeta nueva. Ficha B: PCH-2000, versión 3.65 declarada y sin historial. Separa en cada ficha los datos sobre modelo, firmware y preparación; indica cuál permite afirmar que hubo cambio de firmware.
- **30 días:** Diagnostica y transfiere. Una incidencia dice «el icono desapareció, por tanto hay que cambiar el firmware». Los registros solo muestran versión idéntica antes/después en A y un síntoma visual. Reescribe la incidencia como observación, dos hipótesis y datos pendientes, sin proponer intervención.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-03). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](04-almacenamiento.md).
