# 16 · Game Boy, Color y Advance sin mezclar núcleos

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Los nombres Game Boy, Game Boy Color y Game Boy Advance se parecen, pero no representan exactamente la misma máquina. El **núcleo** interpreta la plataforma; la **BIOS** contiene datos de inicio de una máquina y se distingue del archivo de juego. Vas a separar «elegí el núcleo correcto», «abrió» y «recuperó un guardado» como comprobaciones distintas.

**Antes de empezar:** RetroArch abierto y una prueba autorizada por plataforma que vas a configurar.

![Juego → Familia → Núcleo](../assets/16-game-boy-gbc-gba.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** La palabra Game Boy identifica una familia, no un único sistema.

**¿Para qué?** Elegir Gambatte o gpSP y distinguir datos del juego de la BIOS.

**¿Cómo?** Prueba GB y GBC por separado en Gambatte y GBA en gpSP.

**¿Cuándo usarlo?** Cuando quieras incorporar portátiles de Nintendo a la biblioteca.

## En la práctica

| Sistema | Núcleo | Ruta del caso | Extensión típica |
|---|---|---|---|
| Game Boy | [Gambatte](https://docs.libretro.com/library/gambatte/) | `ux0:roms/gb/` | `.gb` |
| Game Boy Color | Gambatte | `ux0:roms/gbc/` | `.gbc` |
| Game Boy Advance | [gpSP](https://docs.libretro.com/library/gpsp/) | `ux0:roms/gba/` | `.gba` |

1. Carga Gambatte, abre primero un archivo GB; cierra y repite con GBC. Cada uno debe responder por separado. Mantén las carpetas separadas aunque el núcleo sea el mismo.
2. Selecciona gpSP para GBA. Si tu versión menciona BIOS, comprueba el apartado de firmware del núcleo y el mensaje que aparece localmente. El soporte de BIOS incorporada o externa depende de la compilación; si hace falta una externa, no copies archivos de origen dudoso.
3. Guarda dentro de cada juego de prueba y verifica al reabrir. Si solo falla GBA, revisa primero qué núcleo quedó seleccionado; no reinstales Gambatte ni RetroArch entero.

**Observado:** GB, GBC y GBA funcionaron en las pruebas reportadas. **Tu comprobación:** arranque, entrada y guardado por separado; la prueba de GB no cubre GBA.

### Práctica de lectura

Si GB y GBC abren con Gambatte, pero una muestra GBA sigue en la lista sin abrir, ¿qué comprobarías primero? Identifica la plataforma y el núcleo seleccionado antes de atribuir el fallo a todos los archivos o reemplazar RetroArch.

[← Capítulo 15](15-nes-y-super-nintendo.md) · [Capítulo 17 →](17-sega-mega-drive.md)
