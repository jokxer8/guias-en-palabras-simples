# 24 · RetroFlow: organiza la biblioteca y las portadas

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Un catálogo puede mostrar un libro aunque todavía no lo hayas abierto. Con RetroFlow, **detectar** significa encontrarse con una entrada; **mostrar arte** es añadirle una imagen; **lanzar** es intentar abrirla con su aplicación. Esas tres señales se comprueban por separado.

**Antes de empezar:** Comprueba antes un juego por plataforma directamente en su emulador.

![Carpeta → Categoría → Abrir](../assets/24-retroflow-biblioteca.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Mostrar una portada, detectar un archivo y jugar son cosas distintas.

**¿Para qué?** Usar un lanzador como índice visual sin cambiar las rutas al azar.

**¿Cómo?** Asigna una carpeta por categoría, rescanea y abre una muestra desde la biblioteca.

**¿Cuándo usarlo?** Después de configurar emuladores o mover una carpeta real.

## En la práctica

1. Instala y abre [RetroFlow Launcher](https://github.com/jimbob4000/RetroFlow-Launcher). En las opciones de escaneo, identifica la categoría y cambia **solo** su directorio cuando no coincide con tus carpetas. Los nombres de los menús pueden variar; busca **Scan Settings**, **Edit Game Directories** y **Rescan**.
2. Vuelve a escanear. Comprueba primero una entrada de Mega Drive, PSP o PS1. RetroFlow organiza y lanza: para RetroArch, Adrenaline o DaedalusX64 debes verificar que la aplicación correspondiente se encuentra instalada y acepta ese archivo.
3. Si no sale una portada o un fondo, comprueba conexión, nombre y coincidencia en la base de imágenes. Las portadas son opcionales; si el juego abre, no muevas su carpeta para arreglar una portada.
4. Cuando las categorías detecten lo esperado, oculta las que no uses y marca favoritos. Si hay duplicados, revisa si dos categorías leen la misma ruta.

**Mapa de carpetas del proyecto** (simplificado: `vpk` y `roms` son organización propia, no estructura interna completa):

~~~text
ux0:
├── data/retroarch/
├── data/DaedalusX64/Roms/
├── data/RetroFlow/
├── roms/{nes,snes,gb,gbc,gba,genesis,neogeo}/
├── pspemu/ISO/
├── pspemu/PSP/GAME/NombreJuego/EBOOT.PBP
└── vpk/{01-Base,02-Emuladores,03-Opcionales,04-Dependencias}/
~~~

**Resultado reportado:** biblioteca con categorías y arte, e integración PSP/PS1. **Tu comprobación:** abre una muestra desde RetroFlow y vuelve al menú. Si falta el arte pero abre, regístralo como un problema visual.

### Práctica de lectura

Una muestra autorizada abre desde su emulador y se ve en el catálogo, pero no tiene portada. Clasifica el resultado como fallo de lectura, ausencia de arte o falta de prueba. ¿Qué carpeta mantendrías sin mover y por qué?

[← Capítulo 23](23-neo-geo-finalburn-neo.md) · [Capítulo 25 →](25-imagen-y-respaldo-nas.md)
