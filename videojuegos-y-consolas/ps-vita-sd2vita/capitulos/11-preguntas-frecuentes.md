# 11 · Preguntas frecuentes

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **medio y copia** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Una pregunta frecuente orienta; no sustituye la verificación que corresponde al caso.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Si buscas una respuesta rápida, empieza por distinguir **medio** (la tarjeta física), **montaje** (cómo el sistema presenta la tarjeta) y **archivos** (lo que esperas encontrar). Cada pregunta de abajo apunta a una de esas capas. Hoy puedes practicar sin cambiar nada.

**Antes de empezar:** Es una referencia que puedes consultar desde cualquier punto; no tienes que ejecutar nada.

![¿Lee la tarjeta? → ¿Están los datos? → ¿Abren las apps?](../assets/11-preguntas-frecuentes.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Los problemas de formato, montaje y de copia se parecen a primera vista.
- **¿Para qué?** Evitar cambios innecesarios y reconocer qué herramienta resuelve qué problema.
- **¿Cómo?** Decide si necesitas copiar, preparar el medio o diagnosticar el montaje.
- **¿Cuándo usarlo?** Si necesitas confirmar un requisito o elegir el siguiente paso.

**¿Tengo que volver a modificar la consola?** No por cambiar de microSD, si la instalación y su controlador siguen funcionando. Comprueba con la original antes de tocar la configuración.

**¿Por qué desaparecen las aplicaciones?** Una tarjeta vacía o que no monta no ofrece los datos que la Vita buscaba en `ux0:`. Vuelve a la original para distinguir ese caso de un cambio del sistema.

**¿Basta con exFAT?** No necesariamente. También importan el controlador, el modo de preparar el medio, la tabla de particiones cuando corresponda y el contenido de la raíz.

**¿YAMT y StorageMgr son lo mismo?** No. [YAMT](https://github.com/SKGleba/yamt-vita) administra montajes con sus propias condiciones de compatibilidad; [StorageMgr](https://github.com/TeamFAPS/PSVita-StorageMgr) ofrece otro mecanismo de montaje y su propia configuración. No los combines para diagnosticar un cambio de tarjeta.

**¿Necesito USBMC o SwitchSD2Vita?** No en una instalación SD2Vita funcional con YAMT. [USBMC](https://github.com/yifanlu/usbmc) apunta a almacenamiento USB; [SwitchSD2Vita](https://github.com/Applelo/SwitchSD2Vita) es una utilidad distinta y archivada para administrar configuraciones de SD2Vita.

**¿Se puede sin Linux o sin cable de datos?** Sí. Puedes usar un lector con Windows para las tarjetas que Windows lea y FTP por Wi-Fi cuando VitaShell pueda leer el origen. La preparación específica de TexFAT se hace en la Vita.

**¿Por qué cerrar Drive?** Es una prueba diagnóstica reversible. La unidad virtual de Drive coincide con los síntomas reportados en el ticket #85, pero no explica todos los fallos.

**¿Conservaré partidas y aplicaciones?** Puedes conservar los datos de tu instalación si copias completa la unidad correcta y verificas después con tus propias aplicaciones y partidas. Mantén la original hasta demostrarlo.

**¿Puedo elegir más capacidad?** Comprueba las condiciones de tu controlador y el espacio requerido. Que Windows anuncie una capacidad no verifica que todo ese espacio funcione.

**¿Y si la nueva deja de aparecer?** Cancela cualquier formato, apaga y vuelve a la original. Si funciona, sigue la tabla de diagnóstico. Si no, no borres ninguna de las tarjetas.

## Comprueba que lo entendiste

Imagina que Windows detecta la tarjeta, pero no ves una partida en la copia. Clasifica la duda: ver la unidad es evidencia de detección; encontrar y cargar la partida requiere comprobar los archivos. Localiza qué pregunta de la página te ayuda a elegir la siguiente comprobación.

[← Anterior: 10](10-solucion-de-problemas.md) · [Sigue a aplicaciones cuando la tarjeta esté validada →](13-apps-y-carpetas.md)

## Comprueba tu autonomía

**Datos para las actividades:** Tres preguntas ficticias: «¿se puede cambiar formato con destino no confirmado?», «copia tiene 120/121», «ux0: muestra capacidad inesperada».

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Relaciona una duda de formato con el capítulo de identificación. | Una pregunta de formato vinculada a capítulo pertinente y justificación de ese enlace. |
| Intermedia · transfiere | Clasifica un caso de copia y otro de montaje, con capítulo de consulta apropiado. | Dos casos clasificados como copia o montaje, con capítulo relacionado y evidencia que falta. |
| Difícil · decide | Escribe tu propia pregunta de diagnóstico con datos mínimos, sin IP ni credenciales. | Pregunta de diagnóstico que contiene síntomas y contexto mínimo, sin IP, credenciales ni datos privados. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-11) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-11).

**Recuperación activa:**

- **24 horas:** Una consulta dice «no funciona». Reescríbela con versión, síntoma observado, estado de original y pregunta concreta, sin datos privados.
- **7 días:** resuelve [el caso de recuperación del módulo 02](../EVALUACIONES-ACUMULATIVAS.md#recuperación-02) cuando hayas terminado el tramo (si aún no, repite primero la actividad de 24 horas).
- **30 días:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-02) cuando tengas sus requisitos; antes de terminar el tramo, conserva el repaso de 24 horas. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

[Siguiente](12-antes-de-cambiar-la-consola.md).


### Antes de continuar

Ya recorriste las competencias del módulo 02. Intenta [la evaluación acumulativa del módulo 02](../EVALUACIONES-ACUMULATIVAS.md#módulo-02) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-02) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](13-apps-y-carpetas.md).
