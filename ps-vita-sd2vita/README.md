![En palabras simples: PS Vita y SD2Vita](assets/portada.svg)

# PS Vita y SD2Vita: migra tu microSD desde Windows sin perder tus aplicaciones

[← Catálogo de guías](../README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Carpeta de capítulos](capitulos/README.md)

**Desde cero:** [empieza por el capítulo 01](capitulos/01-introduccion.md). El [Plan Maestro](PLAN-MAESTRO.md) indica qué saber antes de cada capítulo, qué comprobar y qué viene después.

**Caso de partida:** una PS Vita 1000, un adaptador SD2Vita Pro y una tarjeta original funcional. Al cambiar a una tarjeta nueva, desaparecieron las aplicaciones. Al reinstalar la original, volvieron a aparecer. El propietario reportó que Win32 Disk Imager abrió después de cerrar Google Drive para escritorio y que la preparación desde Windows le funcionó. La guía distingue ese relato de lo que documenta cada herramienta. No se repitió físicamente la migración para publicar esta edición.

**Elaboración y revisión documental:** 2 de diciembre de 2026. **Nivel:** principiante e intermedio. **Alcance:** migración y diagnóstico de una instalación ya preparada, sin depender de Linux ni de un cable USB de datos. No incluye métodos de modificación inicial del firmware ni enlaces directos a archivos o instaladores.

> [!IMPORTANT]
> Conserva la tarjeta original intacta. Si Windows o la Vita piden formatearla, cancela. La única tarjeta que puedes preparar o borrar es la nueva, después de identificarla y verificar el respaldo.

## Ruta de práctica: sigue estos pasos en orden

1. **Identifica tu consola.** Lee [01](capitulos/01-introduccion.md) a [04](capitulos/04-almacenamiento.md). Si no puedes identificar el controlador o la original no funciona, no formatees.
2. **Respalda la original.** Haz la [primera parte del 07](capitulos/07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar). Si Windows no la lee pero la Vita sí, usa [FTP para guardar la copia en el PC](capitulos/08-transferencia-ftp.md#1-de-la-vita-al-pc-haz-el-respaldo). Verifica la copia y guarda la tarjeta original intacta.
3. **Prepara solo la nueva.** Sigue el [05](capitulos/05-prepara-microsd-en-windows.md) con el método que corresponda a tu controlador. Si Win32 Disk Imager no abre, consulta el [06](capitulos/06-google-drive-y-win32-disk-imager.md) antes de volver a intentar.
4. **Copia a la tarjeta nueva.** Vuelve a la [segunda parte del 07](capitulos/07-migra-tu-instalacion.md#2-elige-la-ruta-para-copiar-a-la-nueva). Si Windows no la lee, el [08 explica cuándo puedes copiar de vuelta por FTP](capitulos/08-transferencia-ftp.md#2-del-pc-a-la-vita-confirma-el-destino-antes-de-escribir). Si no puedes confirmar el destino, quédate en el respaldo.
5. **Verifica el resultado.** Usa la [lista del 09](capitulos/09-validacion-final.md) para comprobar almacenamiento, aplicaciones y partidas. Si algo falla, ve al [diagnóstico del 10](capitulos/10-solucion-de-problemas.md).

## Capítulos disponibles por número

| Capítulo | Qué vas a hacer |
|---|---|
| [01 · PS Vita, homebrew y SD2Vita](capitulos/01-introduccion.md) | Distinguir consola, adaptador y tarjeta. |
| [02 · Prepara lo necesario](capitulos/02-requisitos.md) | Separar lo indispensable de las herramientas opcionales. |
| [03 · Identifica el punto de partida](capitulos/03-consola-y-firmware.md) | No confundir una consola de fábrica con una instalación que ya funciona. |
| [04 · Entiende ux0 y los puntos de montaje](capitulos/04-almacenamiento.md) | Distinguir la tarjeta física del nombre con que la consola la muestra. |
| [05 · Prepara la microSD nueva en Windows](capitulos/05-prepara-microsd-en-windows.md) | Distinguir el sistema de archivos de la tabla de particiones. |
| [06 · Win32 Disk Imager no abre: revisa Google Drive](capitulos/06-google-drive-y-win32-disk-imager.md) | Aislar el fallo de arranque sin volver a borrar la tarjeta. |
| [07 · Migra aplicaciones y partidas sin tocar la original](capitulos/07-migra-tu-instalacion.md) | Copiar la raíz completa y verificarla antes del primer arranque. |
| [08 · Copia por Wi-Fi sin cable de datos](capitulos/08-transferencia-ftp.md) | Usar VitaShell para leer archivos cuando el lector no ayuda. |
| [09 · Comprueba la tarjeta nueva](capitulos/09-validacion-final.md) | Verificar contenido y funcionamiento, no solo que la Vita encienda. |
| [10 · Diagnostica antes de formatear otra vez](capitulos/10-solucion-de-problemas.md) | Cambiar una sola variable para saber dónde falla la migración. |
| [11 · Preguntas frecuentes](capitulos/11-preguntas-frecuentes.md) | Evitar cambios innecesarios y reconocer qué herramienta resuelve qué problema. |

## ¿Por dónde empiezo?

- **Win32 Disk Imager no abre:** empieza por el [capítulo 06](capitulos/06-google-drive-y-win32-disk-imager.md). No necesitas escribir nada para probar si abre.
- **Windows no lee la original:** cancela el aviso y usa el [capítulo 08](capitulos/08-transferencia-ftp.md) si VitaShell sí puede leerla.
- **No sabes si la consola está preparada:** identifica el modelo y el estado en el [capítulo 03](capitulos/03-consola-y-firmware.md). No compres ni formatees hasta saber qué instalación tienes.

## Fuentes y créditos

- [Sony: manual de PS Vita, tipos de tarjetas](https://manuals.playstation.net/document/es/psvita/basic/media.html), para distinguir medios oficiales y ranuras.
- [YAMT](https://github.com/SKGleba/yamt-vita), [VitaDeploy](https://github.com/SKGleba/VitaDeploy) y [VitaShell](https://github.com/TheOfficialFloW/VitaShell), proyectos originales de SKGleba y TheOfficialFloW.
- [YAMT](https://vita.hacks.guide/yamt.html) y [preparación Windows para StorageMgr](https://vita.hacks.guide/storage-format-%28windows%29.html), de Vita Hacks Guide, comunidad emiyl y Nintendo Homebrew. Son procedimientos distintos.
- [Wiki de Win32 Disk Imager](https://sourceforge.net/p/win32diskimager/wiki/Home/) y [ticket #85](https://sourceforge.net/p/win32diskimager/tickets/85/), por el caso de arranque. [Google Drive: transmisión y duplicación](https://support.google.com/drive/answer/13401938), por el comportamiento de la unidad virtual.
- [StorageMgr](https://github.com/TeamFAPS/PSVita-StorageMgr), [USBMC](https://github.com/yifanlu/usbmc) y [SwitchSD2Vita](https://github.com/Applelo/SwitchSD2Vita), consultados para distinguir sus funciones, no como requisitos de esta migración.
