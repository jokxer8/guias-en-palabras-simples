# 03 · Identifica el punto de partida

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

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
