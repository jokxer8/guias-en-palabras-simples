# Plan Maestro · PS Vita y SD2Vita

[← Catálogo](../README.md) · [Índice de la serie](README.md) · [Carpeta de capítulos](capitulos/README.md)

## Empieza aquí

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

## Secuencia publicada · 11 capítulos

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

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta serie, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

## Evidencia y límites

- **Publicados:** 11 capítulos con índice, esquemas y comprobaciones.
- **Reportado en el caso:** regreso de los iconos al reinstalar la original y reapertura de Win32 Disk Imager al cerrar Google Drive.
- **Contrastado documentalmente:** ticket #85, unidad virtual de Google, alcance de MBR y 64 KB para StorageMgr, y ruta TexFAT para YAMT.
- **No ejecutado para esta publicación:** pruebas físicas, formateo de una tarjeta, verificación de partidas específicas ni validación en otros modelos y versiones.
- **Mejora futura:** registrar una migración reproducible con consentimiento, sin publicar copias de licencias, partidas, rutas personales ni direcciones de red.
