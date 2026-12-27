# 10 · Diagnostica antes de formatear otra vez

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **montaje y validación** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Síntoma es dato observado; hipótesis se comprueba mediante una consulta, no repitiendo formato.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Si Windows muestra una letra de unidad pero el contenido no abre, ya tienes dos datos distintos. El **síntoma** describe lo que observaste; una **causa posible** es una explicación que todavía debes poner a prueba. Una comprobación reversible te ayuda a separar ambas cosas sin borrar datos.

**Antes de empezar:** Usa el síntoma exacto. Si la nueva ni siquiera monta, empieza por ese caso de la tabla. Consulta: [04](04-almacenamiento.md), [09](09-validacion-final.md).

![Síntoma → Comprobación → Una decisión](../assets/10-solucion-de-problemas.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Cambiar varias cosas a la vez hace imposible aislar la causa.
- **¿Para qué?** Cambiar una sola variable para saber dónde falla la migración.
- **¿Cómo?** Elige el síntoma exacto y empieza por una comprobación que no borre datos.
- **¿Cuándo usarlo?** Si alguna comprobación falla o Windows y la Vita discrepan.

| Síntoma | Posible causa | Comprobación | Solución recomendada |
|---|---|---|---|
| Win32 Disk Imager no abre | Fallo durante el inicio | ¿Abre antes de seleccionar imagen o medio? | Cierra aplicaciones que montan unidades y prueba de nuevo. |
| Falla al abrir con Drive activo | Conflicto con una unidad virtual | Sal de Drive y repite una sola vez | Si abre, no reformatees por ese síntoma. |
| Windows ve la nueva, la Vita no | Formato, controlador o adaptador | Prueba si la original todavía funciona | Verifica la ruta del controlador activo antes de preparar otra vez. |
| No aparece VitaDeploy | Se cambió el origen de las aplicaciones | Arranca con la original | Si reaparece, revisa la copia y el montaje. |
| Desaparece VitaShell | Cambio de unidad o copia incompleta | Compara la raíz con el respaldo | Restaura archivos de la copia, no el firmware. |
| YAMT no monta SD2Vita | No está activo o la asignación no coincide | Lee Ajustes con la original | Conserva los valores comprobados; no superpongas controladores. |
| Capacidad incorrecta | Volumen incompleto, lector o medio defectuoso | Compara el disco físico, el volumen y la capacidad nominal | Prueba otro lector. Verifica integridad solo en la nueva respaldada. |
| GPT en el procedimiento Windows de StorageMgr | Esquema de particiones incorrecto | Propiedades del disco → Volúmenes | No conviertas la original. Revisa el capítulo 05 para la nueva. |
| Faltan archivos ocultos | Filtros del Explorador o cliente FTP | Compara con el origen viendo ocultos y protegidos | Completa el respaldo y repite la comparación. |
| Adaptador mal insertado | Contacto físico deficiente | Apaga y vuelve a colocarlo sin forzar | Si falla también con la original, revisa adaptador y ranura. |
| Windows pide formatear el origen | No puede leer el volumen | Cancela, no escribas nada | Usa la Vita con la original y transfiere por FTP si la lee. |
| Error copiando | Lector, espacio insuficiente o error de lectura | Anota el primer archivo y comprueba espacio | Cambia una variable, compara y no borres el origen. |
| El lector pierde la unidad | Lector o puerto inestable | Prueba otro puerto y un medio conocido | Evita escribir hasta que la conexión sea estable. |
| Archivos corruptos tras copiar | Fallo de integridad | Compara huellas entre respaldo y destino | Prueba el medio nuevo antes de copiar otra vez. |
| Solo funciona la original | Preparación o copia de la nueva | Confirma controlador, formato y contenido de raíz | Corrige solo lo que no coincide; conserva la original. |

**Detente** si la original deja de funcionar, no sabes cuál es la unidad o aparecen errores de lectura repetidos. No aceptes un aviso de formato para averiguar qué ocurre.

## Comprueba que lo entendiste

En papel: el lector pierde la conexión y la recupera al mover el cable. Elige una sola comprobación que no escriba en la tarjeta. Explica qué podrías aprender de su resultado y por qué aceptar un aviso de formato no ayudaría a comprobar la conexión.

[← Anterior: 09](09-validacion-final.md) · [Siguiente: 11 →](11-preguntas-frecuentes.md)

**Referencia oficial:** [Guía del usuario de Sony](https://manuals.playstation.net/document/gb/psvita/settings/system.html) para el sistema original. No certifica configuraciones de terceros ni autoriza contenido comercial.

## Comprueba tu autonomía

**Datos para las actividades:** Ficha A tarjeta no visible; B tarjeta visible pero falta archivo «nota.txt»; C icono presente en original y ausente en nueva. No se accede al equipo.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Separa síntoma tarjeta no visible y archivo que falta. | Dos síntomas separados con la información mínima para observarlos. |
| Intermedia · transfiere | Propón una consulta de identificación por caso sin hacer cambios. | Consulta de identificación documental por caso; no propone reinstalar, formatear ni ajustar. |
| Difícil · decide | Un icono desaparece solo en la nueva: escribe dos hipótesis, evidencia y condición de detención. | Dos hipótesis para icono ausente en la nueva, evidencia para diferenciarlas y motivo de parada. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-10) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-10).

**Recuperación activa:**

- **24 horas:** Ficha indica nombre de archivo ausente pero catálogo visible. Escribe dos hipótesis y qué inventario pedirías sin actuar.
- **7 días:** Aplica y combina. Fichas A medio no visible; B medio visible pero faltan dos nombres en el inventario; C icono vuelve a figurar con el medio original. Escribe por ficha síntoma, dos posibles explicaciones y una evidencia distinta para descartar alguna, sin tocar el equipo.
- **30 días:** Diagnostica y transfiere. Un diagnóstico propone una misma reparación para A, B y C porque «todo empezó al cambiar tarjeta». Reescríbelo como tres ramas independientes en una tabla, indica en qué rama falta identificación del medio, en cuál comparación de contenido y en cuál información de asignación. Añade una condición de parada común.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-10). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](11-preguntas-frecuentes.md).
