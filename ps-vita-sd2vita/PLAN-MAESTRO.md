# Plan Maestro · PlayStation Vita de cero a multiconsola

[← Catálogo](../README.md) · [Índice de la serie](README.md) · [Carpeta de capítulos](capitulos/README.md)

## Secuencia maestra

| Parte | Entrada | Señal de salida |
|---|---|---|
| 1 · Identificar | [Consola de fábrica o preparada](capitulos/12-antes-de-cambiar-la-consola.md) | Sabes qué modelo tienes y qué ruta aplica. |
| 2 · Almacenamiento | [Ruta de migración](README.md#parte-2--almacenamiento-y-sd2vita) | La nueva funciona y la original sigue intacta. |
| 3 · Aplicaciones y biblioteca | [Instaladores y carpetas](capitulos/13-apps-y-carpetas.md) | Puedes abrir al menos una muestra de cada sistema que decidiste configurar. |
| 4 · Respaldo y mantenimiento | [Imagen y SHA-256](capitulos/25-imagen-y-respaldo-nas.md) | Distingues copia íntegra de restauración validada y sabes qué quedó pendiente. |

## Parte 2 · Detalle de la migración

Los capítulos 01–04 se pueden leer sin modificar ni formatear nada. Para migrar debes tener una Vita ya preparada, una tarjeta original funcional y un respaldo verificado fuera de ambas tarjetas. Esta guía no enseña a modificar una consola de fábrica.

**Objetivo:** Reconocer la instalación, respaldarla y migrarla sin comprometer la tarjeta original. Si falta una ruta segura para copiar, quedarse en el respaldo comprobado es un resultado válido.

Orden de práctica seguro: 01–04 → respaldo en 07 §1 (08 §1 si Windows no lee la original) → 05 → copia en 07 §2 (08 §2 si corresponde) → 09. El 06 resuelve un fallo específico; 10–11 son de consulta. Los capítulos conservan su numeración, no es el orden en que debes escribir en las tarjetas.

## Etapas y señales para avanzar

| Capítulos | Etapa | Señal de que puedes continuar |
|---|---|---|
| 01–04 | Identifica la instalación | Sabes qué controlador está activo y de dónde se leen tus archivos. |
| 07 §1 → 05 | Haz el respaldo antes de preparar la nueva | Puedes abrir los archivos del respaldo fuera de la Vita y distingues físicamente la nueva. |
| 06 / 08 | Toma un desvío solo si lo necesitas | Resuelves el arranque de Win32 Disk Imager sin escribir o accedes por FTP con origen/destino verificados. |
| 07 §2 → 09 | Copia y valida | Pruebas tus propias aplicaciones y partidas y mantienes la original intacta. |
| 10–11 | Diagnostica y consulta | Sabes qué revisar sin repetir un formato ni cambiar varios ajustes a la vez. |

## Secuencia publicada de la Parte 2 · 11 capítulos

| Capítulo | De dónde vienes | Qué debes poder comprobar |
|---|---|---|
| [01 · PS Vita, homebrew y SD2Vita](capitulos/01-introduccion.md) | Ningún capítulo previo. | Puedes señalar qué medio utiliza cada ranura y por qué una microSD no sustituye a la memoria Sony sin un controlador. |
| [02 · Prepara lo necesario](capitulos/02-requisitos.md) | [01](capitulos/01-introduccion.md) | Distingues requisitos de tu ruta y opciones que no necesitas. |
| [03 · Identifica el punto de partida](capitulos/03-consola-y-firmware.md) | [02](capitulos/02-requisitos.md) | Anotas modelo, versión y controlador, o detienes la ruta de migración si no puedes confirmarlos. |
| [04 · Entiende ux0 y los puntos de montaje](capitulos/04-almacenamiento.md) | [03](capitulos/03-consola-y-firmware.md) | Puedes señalar qué medio está en `ux0:` y evitar adivinar el destino. |
| [05 · Prepara la microSD nueva en Windows](capitulos/05-prepara-microsd-en-windows.md) | [04](capitulos/04-almacenamiento.md) y [07 §1](capitulos/07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar) | Puedes identificar la nueva por capacidad y destino y elegir la ruta que corresponde al controlador. |
| [06 · Win32 Disk Imager no abre: revisa Google Drive](capitulos/06-google-drive-y-win32-disk-imager.md) | [05](capitulos/05-prepara-microsd-en-windows.md) | Documentas si cerrar Drive cambió el resultado, sin asumir que sea un fallo universal. |
| [07 · Migra aplicaciones y partidas sin tocar la original](capitulos/07-migra-tu-instalacion.md) | [04](capitulos/04-almacenamiento.md) | Conservas un respaldo verificado; solo das la copia por hecha cuando se comprobó en el destino. |
| [08 · Copia por Wi-Fi sin cable de datos](capitulos/08-transferencia-ftp.md) | [04](capitulos/04-almacenamiento.md), [07](capitulos/07-migra-tu-instalacion.md) | Verificas un archivo transferido o te detienes con el respaldo si no puedes confirmar el destino. |
| [09 · Comprueba la tarjeta nueva](capitulos/09-validacion-final.md) | [07](capitulos/07-migra-tu-instalacion.md) | Verificas arranque, capacidad, aplicaciones y una partida propia; si queda una comprobación pendiente, la anotas. |
| [10 · Diagnostica antes de formatear otra vez](capitulos/10-solucion-de-problemas.md) | [04](capitulos/04-almacenamiento.md), [09](capitulos/09-validacion-final.md) | Pruebas una comprobación reversible y puedes distinguir si la original todavía funciona. |
| [11 · Preguntas frecuentes](capitulos/11-preguntas-frecuentes.md) | Ningún capítulo previo. | Puedes elegir a qué capítulo volver para resolver una duda de copia, montaje o formato. |

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta guía, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

## Evidencia y límites

- **Publicados:** 26 capítulos con índice, esquemas y comprobaciones; los 11 de migración permanecen sin mover.
- **Reportado en el caso:** regreso de los iconos al reinstalar la original y reapertura de Win32 Disk Imager al cerrar Google Drive.
- **Contrastado documentalmente:** ticket #85, unidad virtual de Google, alcance de MBR y 64 KB para StorageMgr, y ruta TexFAT para YAMT.
- **No ejecutado para esta publicación:** pruebas físicas independientes, validación en otros modelos y versiones, imagen maestra al NAS ni restauración de esa imagen. Los resultados en el equipo de Kelvin se identifican como reportados.
- **Mejora futura:** registrar una migración reproducible con consentimiento, sin publicar copias de licencias, partidas, rutas personales ni direcciones de red.

## Capítulos 12–26 · Preparación, aplicaciones y cuidado

| Capítulo | Resultado que puedes comprobar |
|---|---|
| [12 · Identifica una PS Vita de fábrica o ya preparada](capitulos/12-antes-de-cambiar-la-consola.md) | Elegir la ruta correcta antes de cambiar archivos o comprar un adaptador. |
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
| [25 · Respalda la microSD en imagen y verifica la copia en el NAS](capitulos/25-imagen-y-respaldo-nas.md) | Conservar el estado completo de la tarjeta y comprobar que llegó intacto a un segundo equipo. |
| [26 · Verificación final, matriz de errores y glosario](capitulos/26-verifica-y-manten.md) | Mantener una bitácora que separe lo observado de lo pendiente. |

La etapa de aplicaciones es modular: puedes saltar una plataforma que no uses. Haz la primera prueba directamente en el emulador antes de incorporarla a RetroFlow. El cierre exige marcar qué verificaste, no completar todas las plataformas.
