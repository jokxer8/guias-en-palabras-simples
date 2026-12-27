# 06 · Win32 Disk Imager no abre: revisa Google Drive

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **nueva identificada y herramienta** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Error en el arranque del programa y error de acceso al medio son síntomas distintos; no demuestran una causa universal.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Antes de reparar nada, separa tres momentos: **abrió la herramienta**, **reconoció la tarjeta** y **terminó la lectura**. Si falla el primero, todavía no sabes nada de los otros dos. Una **unidad virtual** puede aparecer en Windows con su propia letra aunque no sea la microSD del lector. Esta prueba compara el arranque de la aplicación con una sola diferencia y no escribe en la tarjeta.

**Antes de empezar:** Solo si falla Win32 Disk Imager: basta comprobar si vuelve a abrir, sin escribir la tarjeta. Consulta: [05](05-prepara-microsd-en-windows.md).

![Falla al abrir → Salir de Drive → Reabrir y observar](../assets/06-google-drive-y-win32-disk-imager.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Una aplicación que ni siquiera arranca no se arregla formateando la tarjeta.
- **¿Para qué?** Aislar el fallo de arranque sin volver a borrar la tarjeta.
- **¿Cómo?** Reabre el programa con Drive cerrado y comprueba si aparece la tarjeta.
- **¿Cuándo usarlo?** Cuando el programa falla antes de escribir o ni siquiera abre.

## El hallazgo que evitó repetir el formato

**Caso reportado por el propietario:** Win32 Disk Imager no funcionaba con Google Drive para escritorio abierto. Después de salir de Drive, el programa volvió a abrir. Repetir el formateo no resolvía ese fallo de arranque.

**Evidencia externa:** el [ticket #85 de Win32 Disk Imager](https://sourceforge.net/p/win32diskimager/tickets/85/) se abrió el 18 de julio de 2020. Su autor informó que la versión 1.0 arrancaba al desconectar Google File Stream y otros usuarios describieron resultados semejantes. El ticket sigue abierto en la revisión consultada. [Google confirma que la transmisión monta una unidad virtual](https://support.google.com/drive/answer/13401938). La interferencia durante la detección de unidades es una explicación posible, no un diagnóstico demostrado para todos los equipos.

## Prueba reversible

1. Deja que termine la sincronización de archivos en uso. Abre el icono de **Google Drive** en el área de notificaciones de Windows y elige **Salir** desde el menú de configuración. Cerrar una pestaña del navegador no cierra Drive para escritorio.
2. Comprueba que el icono desaparezca y, si usabas transmisión, que ya no se vea la unidad de Drive. Cierra también cualquier ventana previa de Win32 Disk Imager.
3. Inicia de nuevo Win32 Disk Imager. Primero verifica que abra. Después comprueba si reconoce la microSD por letra y capacidad. No hace falta pulsar **Write** para verificar el arranque.
4. Si sigue fallando, revisa el lector, la letra de la unidad y los permisos. Si el programa abre, pero no puede escribir, comprueba que la imagen esté en una ruta local y que el lector no esté protegido contra escritura. No instales ejecutables modificados sugeridos en comentarios.

Puedes volver a abrir Drive al terminar. No hace falta desinstalarlo para probar esta hipótesis.

## Si abre pero falla al leer: Error 21

En una lectura del proyecto, Win32 Disk Imager alcanzó aproximadamente el 93 % y mostró «El dispositivo no está listo». No se confirmó la causa. Puede ser un lector inestable, una desconexión o un fallo de lectura. No es lo mismo que el fallo al abrir, y tampoco equivale a un error de escritura. No uses una imagen parcial para restaurar. Consulta [cómo comprobar una lectura completa](25-imagen-y-respaldo-nas.md).

## Comprueba que lo entendiste

En papel: la aplicación no abría; después de cerrar Drive, abre pero no muestra la tarjeta. Clasifica por separado qué quedó comprobado y qué falta. Abrir el programa confirma el arranque, no la detección de la tarjeta ni una copia.

**Vuelve a la práctica:** si el programa ya abre y estás usando el método de Windows, vuelve a [preparar la nueva](05-prepara-microsd-en-windows.md#ruta-de-windows-con-win32-disk-imager). Si no abre, conserva la original y no repitas el formateo.

**Lectura por número:** [← Anterior: 05](05-prepara-microsd-en-windows.md) · [Siguiente: 07 →](07-migra-tu-instalacion.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Ficha A programa no abre; B abre y muestra «dispositivo no listo». Maqueta adicional antes y después de cerrar app en entorno ficticio: antes no abre, después abre; en B sigue el mensaje.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica «no abre» y «dispositivo no listo». | Dos síntomas clasificados según programa o dispositivo, sin atribuir una causa comprobada. |
| Intermedia · transfiere | Diseña una comparación de estado antes y después de cerrar una aplicación sin cambiar datos. | Diseño antes/después con una sola variable reversible y observación prevista para ambas etapas. |
| Difícil · decide | Si sigue el error, propone una nota de diagnóstico del lector y definición de pendiente. | Nota con síntoma exacto, comprobación del lector no invasiva y declaración de incertidumbre si persiste. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-06) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-06).

**Recuperación activa:**

- **24 horas:** Programa abre pero lector no figura en inventario ficticio. Clasifica los síntomas y explica qué no puedes concluir.
- **7 días:** Aplica y combina. Registro ficticio de programa A: antes no abre, después de retirar de la ecuación una aplicación auxiliar sí abre; lector sigue ausente. Programa B abre desde el principio y muestra «dispositivo no listo». Clasifica qué variable cambió, qué síntoma persiste y qué no se puede concluir.
- **30 días:** Diagnostica y transfiere. Una bitácora declara «se arregló el lector» solo porque ahora abre la ventana. El inventario posterior sigue sin lector identificado. Revisa la bitácora: separa resultado de interfaz, resultado de acceso al medio e hipótesis pendiente; propone la siguiente comprobación documental de una variable.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-06). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](07-migra-tu-instalacion.md).
