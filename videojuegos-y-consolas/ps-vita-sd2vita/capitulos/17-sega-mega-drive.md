# 17 · Mega Drive y Genesis son la misma familia

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** RetroArch validado y un archivo autorizado para Mega Drive.

![Genesis → Mega Drive → Una carpeta](../assets/17-sega-mega-drive.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** El nombre regional puede cambiar aunque el sistema sea el mismo.

**¿Para qué?** Evitar categorías y copias duplicadas.

**¿Cómo?** Utiliza Genesis Plus GX y luego asocia una sola categoría en el lanzador.

**¿Cuándo usarlo?** Al incorporar juegos de Mega Drive o Genesis a una biblioteca existente.

## En la práctica

1. Guarda tu muestra en `ux0:roms/genesis/` o en una carpeta equivalente. [Genesis Plus GX](https://docs.libretro.com/library/genesis_plus_gx/) distingue formatos y plataformas; para Mega Drive son habituales `.md`, `.bin`, `.gen` y `.smd`. Una extensión genérica como `.bin` no identifica por sí sola la plataforma.
2. Abre primero el juego con Genesis Plus GX desde RetroArch. Comprueba imagen, audio y controles. No intentes resolver un fallo del núcleo moviendo carpetas de RetroFlow.
3. Solo después, asigna esa carpeta a **Sega Mega Drive** en RetroFlow y vuelve a escanear. Si aparecen dos categorías, conserva la que corresponde a la carpeta real; verifica antes de borrar archivos.
   
**Observado:** se reportaron imagen, sonido, controles, portadas y fondos para la categoría configurada. **Qué debe verse:** un solo registro de tu archivo de prueba. Si no hay portada pero puedes jugar, el problema es de presentación, no del emulador.

[← Capítulo 16](16-game-boy-gbc-gba.md) · [Capítulo 18 →](18-vita-db-y-dependencias.md)
