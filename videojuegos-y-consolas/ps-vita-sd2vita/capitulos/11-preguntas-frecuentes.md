# 11 · Preguntas frecuentes

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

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
