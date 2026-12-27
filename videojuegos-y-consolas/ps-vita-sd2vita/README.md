# PlayStation Vita de cero a multiconsola

![En palabras simples · PlayStation Vita de cero a multiconsola](assets/portada-en-palabras-simples.svg)

[← Videojuegos y consolas](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** En desarrollo · 26 capítulos publicados.

Identifica, organiza y respalda.

## Antes de empezar

Puedes leer el primer capítulo sin cambiar la consola. Antes de una práctica de almacenamiento, identifica el modelo y protege tus partidas.

## Empieza aquí

[Abre el primer capítulo](capitulos/12-antes-de-cambiar-la-consola.md). Si estás migrando una tarjeta que ya funciona, sigue el recorrido de almacenamiento que aparece más abajo.

## Tu ruta de aprendizaje

![Identifica el modelo y el medio → Comprueba tu respaldo → Verifica una copia aparte](assets/mapa-del-recorrido.svg)

1. Identifica el modelo y el medio.
2. Comprueba tu respaldo.
3. Verifica una copia aparte.

**Meta del recorrido:** Organizar una biblioteca y distinguir una copia existente de una recuperación comprobada.

## Una prueba para aterrizarlo

Antes de cambiar una tarjeta, anota dónde están las partidas y abre una copia de prueba. Copiar la biblioteca de juegos no demuestra que el progreso quedó respaldado.

**Evidencia que puedes guardar al terminar:** Una ruta de lectura según el estado de la consola y una lista para distinguir copia, lectura y recuperación; sin asumir que todos los equipos tienen la misma configuración.

De identificar tu consola a organizar y verificar una biblioteca de emulación. Se conservan los 11 capítulos originales de SD2Vita y se suman 15 sin mover ni repetir archivos. [Cambios y fuentes](REVISION.md).

**Caso práctico de Kelvin:** PS Vita 1000, `3.65 変革-2`, HENkaku/Ensō, YAMT y SD2Vita Pro. La nueva tarjeta mostraba aproximadamente 116 GiB. Se usó Windows con lector cuando el volumen era legible y la Vita se conectó por Wi-Fi cuando hacía falta. No había un cable USB funcional para transferir datos. En esa instalación, YAMT quedó activo con **ux0: SD2Vita** y **uma0: Memory Card**; no copies ese ajuste a otro equipo sin identificar sus medios.

```mermaid
flowchart TD
    A["Identifica modelo, firmware y estado"] --> B{"¿Ya está preparada?"}
    B -->|"No o no sé"| C["Consulta los requisitos y qué admite Sony"]
    B -->|"Sí"| D{"¿Migras a otra tarjeta?"}
    D -->|"Sí"| E["Respalda la original, prepara solo la nueva y valida"]
    D -->|"No"| F["Confirma el montaje y el gestor de archivos"]
    E --> F
    F --> G["Prueba emuladores de uno en uno"]
    G --> H["Ordena tu biblioteca y verifica partidas"]
    H --> I["Crea la imagen y comprueba la copia en el NAS"]
```

## Parte 1 · Identifica el punto de partida

- **Vita de fábrica o estado desconocido:** abre el [12 · Identifica una PS Vita de fábrica o ya preparada](capitulos/12-antes-de-cambiar-la-consola.md). Puedes identificar modelo, versión y almacenamiento admitido antes de decidir qué hacer. No incluye un procedimiento de explotación o modificación inicial del firmware.
- **Vita preparada con una tarjeta que ya funciona:** si la vas a sustituir, entra en la Parte 2. Si ya verificaste la tarjeta, puedes ir a la Parte 3.

## Parte 2 · Almacenamiento y SD2Vita

Esta es la guía original, sin mover sus enlaces ni duplicar capítulos.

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

## Parte 3 · Apps, emulación y biblioteca

| Capítulo | Objetivo |
|---|---|
| [13 · Prepara las carpetas e instala un VPK propio](capitulos/13-apps-y-carpetas.md) | Reducir extracciones de la microSD y saber qué archivo corresponde a cada herramienta. |
| [14 · RetroArch: abre un núcleo, prueba y guarda](capitulos/14-retroarch-primera-prueba.md) | Saber si falla RetroArch, el motor de emulación, el archivo o los controles. |
| [15 · NES y Super Nintendo: prueba una consola a la vez](capitulos/15-nes-y-super-nintendo.md) | Asociar una extensión y una biblioteca a su núcleo sin adivinar. |
| [16 · Game Boy, Color y Advance sin mezclar núcleos](capitulos/16-game-boy-gbc-gba.md) | Elegir Gambatte o gpSP y distinguir datos del juego de la BIOS. |
| [17 · Mega Drive y Genesis son la misma familia](capitulos/17-sega-mega-drive.md) | Evitar categorías y copias duplicadas. |
| [18 · VitaDB y dependencias: instala solo lo necesario](capitulos/18-vita-db-y-dependencias.md) | Separar actualización de una aplicación, requisito obligatorio y comodidad opcional. |
| [19 · Nintendo 64 con DaedalusX64: diagnostica el compilador gráfico](capitulos/19-nintendo-64-daedalusx64.md) | Separar un error de la aplicación de la compatibilidad de cada título. |
| [20 · PSP con Adrenaline: comprueba primero el menú](capitulos/20-psp-adrenaline.md) | Distinguir instalación inicial, ruta del juego y problema del archivo. |
| [21 · PlayStation 1: identifica EBOOT.PBP y los datos dañados](capitulos/21-ps1-eboot.md) | Evitar borrar juegos funcionales por un fallo individual. |
| [22 · PKGj, catálogos y licencias: qué se comprobó](capitulos/22-paquetes-licencias.md) | Distinguir conexión, espacio, instalación y permiso de uso. |
| [23 · Neo Geo y FBNeo: diagnostica BIOS, ROMset y CRC](capitulos/23-neo-geo-finalburn-neo.md) | Encontrar el componente que no coincide sin cambiar cinco cosas a la vez. |
| [24 · RetroFlow: organiza la biblioteca y las portadas](capitulos/24-retroflow-biblioteca.md) | Usar un lanzador como índice visual sin cambiar las rutas al azar. |

## Parte 4 · Respaldo y mantenimiento

- [25 · Respalda la microSD en imagen y verifica la copia en el NAS](capitulos/25-imagen-y-respaldo-nas.md)
- [26 · Verificación final, matriz de errores y glosario](capitulos/26-verifica-y-manten.md)

**Evidencia:** se distinguen procedimientos de los autores, pruebas reportadas en la Vita del proyecto y pasos pendientes. La imagen maestra en el NAS y una restauración de prueba todavía no se han realizado en este caso.

## Fuentes y créditos

- [Sony: manual de PS Vita, tipos de tarjetas](https://manuals.playstation.net/document/es/psvita/basic/media.html), para distinguir medios oficiales y ranuras.
- [YAMT](https://github.com/SKGleba/yamt-vita), [VitaDeploy](https://github.com/SKGleba/VitaDeploy) y [VitaShell](https://github.com/TheOfficialFloW/VitaShell), proyectos originales de SKGleba y TheOfficialFloW.
- [YAMT](https://vita.hacks.guide/yamt.html) y [preparación Windows para StorageMgr](https://vita.hacks.guide/storage-format-%28windows%29.html), de Vita Hacks Guide, comunidad emiyl y Nintendo Homebrew. Son procedimientos distintos.
- [Wiki de Win32 Disk Imager](https://sourceforge.net/p/win32diskimager/wiki/Home/) y [ticket #85](https://sourceforge.net/p/win32diskimager/tickets/85/), por el caso de arranque. [Google Drive: transmisión y duplicación](https://support.google.com/drive/answer/13401938), por el comportamiento de la unidad virtual.
- [StorageMgr](https://github.com/TeamFAPS/PSVita-StorageMgr), [USBMC](https://github.com/yifanlu/usbmc) y [SwitchSD2Vita](https://github.com/Applelo/SwitchSD2Vita), consultados para distinguir sus funciones, no como requisitos de esta migración.

## Evaluaciones acumulativas

Al cerrar cada módulo, resuelve un caso nuevo que combina los capítulos anteriores. [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación separada](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md). No se agregan capítulos ni se altera el recorrido. Las evaluaciones no certifican dominio profesional ni ejecución real sin evidencia.


## Recorrido de evaluación · 3.1

Comienza por la entrada indicada en la guía. Cada cierre conduce a una evaluación acumulativa con datos concretos y una segunda oportunidad de recuperación. La práctica diaria usa autonomía 0–4, y el cierre usa la rúbrica de 100; el nivel de ayuda se registra aparte. Leer no acredita ejecución.

[Matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.md) · [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md)

- 12 primero, después 01–04: [evaluación 01](EVALUACIONES-ACUMULATIVAS.md#módulo-01) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-01).
- 05–11: [evaluación 02](EVALUACIONES-ACUMULATIVAS.md#módulo-02) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-02).
- 13–24: [evaluación 03](EVALUACIONES-ACUMULATIVAS.md#módulo-03) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-03).
- 25–26: [evaluación 04](EVALUACIONES-ACUMULATIVAS.md#módulo-04) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-04).
