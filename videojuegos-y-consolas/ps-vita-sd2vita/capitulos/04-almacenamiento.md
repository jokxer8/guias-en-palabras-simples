# 04 · Entiende ux0 y los puntos de montaje

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Una dirección en pantalla y una tarjeta en la mano no son la misma cosa. El **punto de montaje** es el nombre bajo el que el sistema te muestra el contenido de un medio. Piensa en una caja con una etiqueta: si alguien coloca la etiqueta en otra caja, cambia lo que encuentras al abrirla, no lo que hay en la caja anterior. Hoy vas a observar esa diferencia sin cambiar ajustes.

**Antes de empezar:** En la consola que ya funciona, mira la asignación de almacenamiento sin cambiarla. Consulta: [03](03-consola-y-firmware.md).

![microSD original → YAMT → ux0: principal](../assets/04-almacenamiento.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Dos tarjetas pueden ocupar el mismo punto de montaje en momentos distintos.
- **¿Para qué?** Distinguir la tarjeta física del nombre con que la consola la muestra.
- **¿Cómo?** Identifica qué unidad contiene tus aplicaciones.
- **¿Cuándo usarlo?** Cuando cambia el contenido visible tras sustituir la tarjeta.

## Dónde están realmente las aplicaciones

Montar una unidad es asignar un nombre al que el sistema puede acceder. El nombre no es el disco: si cambias lo que apunta a **ux0:**, la consola empieza a buscar los archivos en otro lugar.

| Nombre | Significado práctico |
|---|---|
| `ux0:` | Almacenamiento principal de usuario. Aquí suele estar el contenido de las aplicaciones. |
| `uma0:` | Punto de montaje adicional, según la configuración. |
| `ur0:` | Almacenamiento interno del sistema, distinto de la microSD. No lo borres ni lo sustituyas. |
| `imc0:` | Nombre asociado al almacenamiento interno de usuario cuando está disponible y se monta así. |

**Configuración comunicada para este caso:** YAMT activado, `ux0:` asignado a SD2Vita y `uma0:` a Memory Card. Los valores de otra Vita pueden variar. En una primera transferencia entre la memoria Sony y SD2Vita, la [documentación comunitaria de YAMT](https://vita.hacks.guide/yamt.html) usa **Default** de forma temporal para mantener el origen como principal. No hace falta imitar ese ajuste si estás sustituyendo una microSD ya funcional por otra con la misma copia.

## Comprueba que lo entendiste

En papel, imagina que la etiqueta de almacenamiento principal ayer correspondía a una tarjeta con tus partidas y hoy a otra vacía. Predice qué verías en pantalla y explica por qué eso no prueba que se borraron las partidas de la anterior.

**Siguiente paso de práctica:** con el origen identificado, [respalda la original](07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar). Todavía no formatees.

**Lectura por número:** [← Anterior: 03](03-consola-y-firmware.md) · [Siguiente: 05 →](05-prepara-microsd-en-windows.md)
