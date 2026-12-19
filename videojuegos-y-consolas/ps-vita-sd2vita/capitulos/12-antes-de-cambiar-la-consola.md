# 12 · Identifica una PS Vita de fábrica o ya preparada

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de tocar la consola

Antes de escoger un accesorio, necesitas saber qué consola tienes y qué almacenamiento ya funciona. El **modelo** identifica el equipo; el **firmware** es la versión del software del sistema. Hoy solo vas a mirar la carcasa y la pantalla de información y anotar lo que encuentres. No vas a instalar, formatear ni cambiar la consola.

**Antes de empezar:** Para esta comprobación solo necesitas la consola encendida, papel y, si existe, la tarjeta que ya funcionaba.

![Modelo → Versión → Punto de partida](../assets/12-antes-de-cambiar-la-consola.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** No perder una instalación que funciona al confundir un problema de almacenamiento con uno de firmware.

**¿Para qué?** Elegir la ruta correcta antes de cambiar archivos o comprar un adaptador.

**¿Cómo?** Anota modelo, versión exacta, medio que funciona y estado de los ajustes.

**¿Cuándo usarlo?** Antes de cambiar de tarjeta, actualizar o intentar recuperar una aplicación.

## En la práctica

### Lo primero no es instalar: es identificar

1. Lee el código **PCH** de la carcasa. La serie PCH-1000 original usa pantalla OLED y conector propietario; la PCH-2000 usa pantalla LCD, micro-USB y dispone de almacenamiento interno para el usuario con las condiciones que describe Sony. No asumas que ambas tienen las mismas opciones sin tarjeta Sony.
2. En **Ajustes → Sistema → Información del sistema**, anota la versión tal como aparece. *Firmware* es el software del sistema; *homebrew* es software independiente. VitaDeploy reúne herramientas de mantenimiento y VitaShell administra archivos. HENkaku, Ensō y YAMT no son equivalentes: describen, respectivamente, el entorno homebrew, su persistencia al arranque y la gestión de montajes.
3. Si la tarjeta original funciona y ya existe un entorno homebrew, conserva esa configuración y ve a [la ruta de almacenamiento](../README.md#parte-2--almacenamiento-y-sd2vita). Si nunca fue preparada, el punto de partida es la memoria admitida por Sony y sus herramientas oficiales. Una SD2Vita no sustituye automáticamente a la tarjeta Sony en una consola de fábrica. Esta guía no contiene instrucciones para explotar o modificar el firmware inicial ni para reparticionar la memoria interna.
4. Apaga del todo antes de retirar cualquier tarjeta. Si la consola pide formatear la original, cancela. Si no puedes confirmar qué entorno tienes, no pruebes métodos de otro firmware.

**Ejemplo del proyecto:** PS Vita 1000, versión que se mostró como `3.65 変革-2`, HENkaku/Ensō y YAMT ya presentes en la etapa de migración. Esa pantalla es una observación de ese equipo, no un requisito universal.

**Comprueba antes de avanzar:** escribe «de fábrica», «preparada con almacenamiento funcional» o «estado sin confirmar». Si no puedes identificarla, detente en la clasificación. [Manual de Sony: tipos de tarjetas](https://manuals.playstation.net/document/es/psvita/basic/media.html).

### Práctica de lectura

Dos personas anotan la misma versión de software. Una puede abrir contenido de la tarjeta que venía usando; la otra no ha revisado la tarjeta ni los ajustes. ¿Qué puede afirmar cada una sin cambiar nada? Distingue el dato observado (la versión) de lo que aún falta confirmar (el estado del almacenamiento).

[← Índice: elige tu recorrido](../README.md) · [Parte 2: almacenamiento →](../README.md#parte-2--almacenamiento-y-sd2vita) · [Aplicaciones si ya validaste la tarjeta →](13-apps-y-carpetas.md)
