# 19 · Nintendo 64 con DaedalusX64: diagnostica el compilador gráfico

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** Consola preparada, administrador de archivos y una muestra N64 autorizada. Lee el [capítulo 18](18-vita-db-y-dependencias.md) si falta una dependencia.

![Dependencia → Arranque → Compatibilidad](../assets/19-nintendo-64-daedalusx64.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Que un juego aparezca en la lista no demuestra que se pueda ejecutar.

**¿Para qué?** Separar un error de la aplicación de la compatibilidad de cada título.

**¿Cómo?** Primero abre DaedalusX64 sin juegos; luego clasifica una prueba por título.

**¿Cuándo usarlo?** Cuando añadas Nintendo 64 o veas un error de libshacccg.

## En la práctica

1. Usa la documentación de [DaedalusX64-vitaGL](https://github.com/Rinnegatamante/DaedalusX64-vitaGL) para emparejar el VPK de tu versión con sus datos. En el caso práctico se usó `ux0:data/DaedalusX64/Roms/`. Formatos comunes: `.z64`, `.n64` y `.v64`. Respeta las carpetas indicadas para tu versión.
2. Si sale `Runtime shader compiler (libshacccg.suprx) is not installed.`, resuelve primero la dependencia indicada por el autor. En el caso se comprobó el entorno con VitaDB Downloader, PSM Runtime y ShaRKF00D; `ur0:data/libshacccg.suprx` identifica la biblioteca del compilador, no una ROM. No sustituyas manualmente archivos de sistema con una copia descargada al azar. No añadas plugins al tanteo.
3. Abre el emulador, carga un archivo, prueba controles y sonido y usa la opción de salir o volver a la lista de tu versión. Si el emulador abre pero ese juego va lento, vuelve a los ajustes por defecto y cambia solo una opción **por juego**. No confundas una imagen de portada con evidencia de compatibilidad.
4. Anota **detectado / arranca / jugable en la prueba**. El caso reportó 68 archivos detectados y un arranque jugable de *Super Mario 64*, con buen rendimiento observado por Kelvin, sin medición de FPS. No se probaron 68 juegos.

**Tu comprobación:** confirma que el mensaje de dependencia desapareció y que un juego responde a los controles; son dos resultados diferentes.

[← Capítulo 18](18-vita-db-y-dependencias.md) · [Capítulo 20 →](20-psp-adrenaline.md)
