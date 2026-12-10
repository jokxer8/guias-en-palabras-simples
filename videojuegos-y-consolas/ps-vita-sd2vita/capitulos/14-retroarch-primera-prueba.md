# 14 · RetroArch: abre un núcleo, prueba y guarda

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** Una Vita ya preparada, almacenamiento validado y un archivo de prueba de distribución autorizada.

![App → Núcleo → Prueba](../assets/14-retroarch-primera-prueba.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** La aplicación y el núcleo cumplen funciones diferentes.

**¿Para qué?** Saber si falla RetroArch, el motor de emulación, el archivo o los controles.

**¿Cómo?** Instala la aplicación y sus datos, y prueba una sola plataforma.

**¿Cuándo usarlo?** Antes de escanear una biblioteca completa o cambiar opciones avanzadas.

## En la práctica

1. En una consola ya preparada, instala el VPK de RetroArch siguiendo el [proyecto Libretro](https://docs.libretro.com/guides/install-psv/). Si la versión incluye un paquete de datos adicional, copia su contenido según la estructura indicada, con los recursos de RetroArch bajo `ux0:data/retroarch/`. Evita crear accidentalmente `retroarch/retroarch/`.
2. Abre RetroArch. **Load Core** elige el motor de una plataforma; **Load Content** abre tu archivo de prueba. Si el núcleo no aparece, revisa la distribución y versión de Vita antes de copiar complementos de otro equipo.
3. Prueba dirección, dos botones y audio. En controles, cambia solo un ajuste cada vez. En nuestro equipo el atajo de menú fue **L + R + START + SELECT**; comprueba tu combinación en **Settings → Input → Hotkeys**, porque puede variar.
4. Haz un guardado **dentro del juego** y comprueba que reaparece al cerrar y volver a abrir. Prueba aparte un **estado guardado**, que congela el instante del emulador y depende más de la versión del núcleo. Cierra el contenido antes de extraer la tarjeta o apagar.

**Qué debe verse:** primero el nombre del núcleo y luego una imagen que responde a los botones. Si un título abre con pantalla negra, comprueba otro archivo autorizado y conocido de esa misma plataforma antes de cambiar de núcleo. [Documentación de RetroArch](https://docs.libretro.com/).

[← Capítulo 13](13-apps-y-carpetas.md) · [Capítulo 15 →](15-nes-y-super-nintendo.md)
