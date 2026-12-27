# Plan Maestro · PlayStation Vita de cero a multiconsola

[← Catálogo](../../README.md) · [Índice de la serie](README.md) · [Carpeta de capítulos](capitulos/README.md)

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

## Recorrido de la Parte 2 · 11 capítulos

| Capítulo | De dónde vienes | Qué debes poder comprobar | Estado |
|---|---|---|---|
| [01 · PS Vita, homebrew y SD2Vita](capitulos/01-introduccion.md) | Ningún capítulo previo. | Puedes señalar qué medio utiliza cada ranura y por qué una microSD no sustituye a la memoria Sony sin un controlador. | Publicado |
| [02 · Prepara lo necesario](capitulos/02-requisitos.md) | [01](capitulos/01-introduccion.md) | Distingues requisitos de tu ruta y opciones que no necesitas. | Publicado |
| [03 · Identifica el punto de partida](capitulos/03-consola-y-firmware.md) | [02](capitulos/02-requisitos.md) | Anotas modelo, versión y controlador, o detienes la ruta de migración si no puedes confirmarlos. | Publicado |
| [04 · Entiende ux0 y los puntos de montaje](capitulos/04-almacenamiento.md) | [03](capitulos/03-consola-y-firmware.md) | Puedes señalar qué medio está en `ux0:` y evitar adivinar el destino. | Publicado |
| [05 · Prepara la microSD nueva en Windows](capitulos/05-prepara-microsd-en-windows.md) | [04](capitulos/04-almacenamiento.md) y [07 §1](capitulos/07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar) | Puedes identificar la nueva por capacidad y destino y elegir la ruta que corresponde al controlador. | Publicado |
| [06 · Win32 Disk Imager no abre: revisa Google Drive](capitulos/06-google-drive-y-win32-disk-imager.md) | [05](capitulos/05-prepara-microsd-en-windows.md) | Documentas si cerrar Drive cambió el resultado, sin asumir que sea un fallo universal. | Publicado |
| [07 · Migra aplicaciones y partidas sin tocar la original](capitulos/07-migra-tu-instalacion.md) | [04](capitulos/04-almacenamiento.md) | Conservas un respaldo verificado; solo das la copia por hecha cuando se comprobó en el destino. | Publicado |
| [08 · Copia por Wi-Fi sin cable de datos](capitulos/08-transferencia-ftp.md) | [04](capitulos/04-almacenamiento.md), [07](capitulos/07-migra-tu-instalacion.md) | Verificas un archivo transferido o te detienes con el respaldo si no puedes confirmar el destino. | Publicado |
| [09 · Comprueba la tarjeta nueva](capitulos/09-validacion-final.md) | [07](capitulos/07-migra-tu-instalacion.md) | Verificas arranque, capacidad, aplicaciones y una partida propia; si queda una comprobación pendiente, la anotas. | Publicado |
| [10 · Diagnostica antes de formatear otra vez](capitulos/10-solucion-de-problemas.md) | [04](capitulos/04-almacenamiento.md), [09](capitulos/09-validacion-final.md) | Pruebas una comprobación reversible y puedes distinguir si la original todavía funciona. | Publicado |
| [11 · Preguntas frecuentes](capitulos/11-preguntas-frecuentes.md) | Ningún capítulo previo. | Puedes elegir a qué capítulo volver para resolver una duda de copia, montaje o formato. | Publicado |

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta guía, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

## Evidencia y límites

Los capítulos 27–29 son una ampliación opcional de mantenimiento. El capítulo 12 sigue siendo el punto de entrada: conserva el recorrido de las cuatro partes y los archivos ya publicados.

- **Publicados:** 26 capítulos con índice, esquemas y comprobaciones; los 11 de migración permanecen sin mover.
- **Reportado en el caso:** regreso de los iconos al reinstalar la original y reapertura de Win32 Disk Imager al cerrar Google Drive.
- **Contrastado documentalmente:** ticket #85, unidad virtual de Google, alcance de MBR y 64 KB para StorageMgr, y ruta TexFAT para YAMT.
- **No ejecutado para esta publicación:** pruebas físicas independientes, validación en otros modelos y versiones, imagen maestra al NAS ni restauración de esa imagen. Los resultados en el equipo de Kelvin se identifican como reportados.
- **Mejora futura:** registrar una migración reproducible con consentimiento, sin publicar copias de licencias, partidas, rutas personales ni direcciones de red.

## Capítulos 12–32 · Preparación, cuidado y práctica final

La tabla combina capítulos disponibles y próximos capítulos en el orden de aprendizaje. **Pendiente** significa planificado, sin archivo ni fecha comprometida; **Publicado** significa que el capítulo está accesible, no que el lector ya hizo la práctica.

| Capítulo | Aprende antes | Resultado que puedes comprobar | Estado |
|---|---|---|---|
| [12 · Identifica una PS Vita de fábrica o ya preparada](capitulos/12-antes-de-cambiar-la-consola.md) | Ninguno | Elegir la ruta correcta antes de cambiar archivos o comprar un adaptador. | Publicado |
| [13 · Prepara las carpetas e instala un VPK propio](capitulos/13-apps-y-carpetas.md) | 12 | Reducir extracciones de la microSD y saber qué archivo corresponde a cada herramienta. | Publicado |
| [14 · RetroArch: abre un núcleo, prueba y guarda](capitulos/14-retroarch-primera-prueba.md) | 12 y 13 | Saber si falla RetroArch, el motor de emulación, el archivo o los controles. | Publicado |
| [15 · NES y Super Nintendo: prueba una consola a la vez](capitulos/15-nes-y-super-nintendo.md) | 14 | Asociar una extensión y una biblioteca a su núcleo sin adivinar. | Publicado |
| [16 · Game Boy, Color y Advance sin mezclar núcleos](capitulos/16-game-boy-gbc-gba.md) | 14 | Elegir Gambatte o gpSP y distinguir datos del juego de la BIOS. | Publicado |
| [17 · Mega Drive y Genesis son la misma familia](capitulos/17-sega-mega-drive.md) | 14 | Evitar categorías y copias duplicadas. | Publicado |
| [18 · VitaDB y dependencias: instala solo lo necesario](capitulos/18-vita-db-y-dependencias.md) | 12 y 13 | Separar actualización de una aplicación, requisito obligatorio y comodidad opcional. | Publicado |
| [19 · Nintendo 64 con DaedalusX64: diagnostica el compilador gráfico](capitulos/19-nintendo-64-daedalusx64.md) | 13 y 18 | Separar un error de la aplicación de la compatibilidad de cada título. | Publicado |
| [20 · PSP con Adrenaline: comprueba primero el menú](capitulos/20-psp-adrenaline.md) | 12 y 13 | Distinguir instalación inicial, ruta del juego y problema del archivo. | Publicado |
| [21 · PlayStation 1: identifica EBOOT.PBP y los datos dañados](capitulos/21-ps1-eboot.md) | 20 | Evitar borrar juegos funcionales por un fallo individual. | Publicado |
| [22 · PKGj, catálogos y licencias: qué se comprobó](capitulos/22-paquetes-licencias.md) | 12 y 13 | Distinguir conexión, espacio, instalación y permiso de uso. | Publicado |
| [23 · Neo Geo y FBNeo: diagnostica BIOS, ROMset y CRC](capitulos/23-neo-geo-finalburn-neo.md) | 14 | Encontrar el componente que no coincide sin cambiar cinco cosas a la vez. | Publicado |
| [24 · RetroFlow: organiza la biblioteca y las portadas](capitulos/24-retroflow-biblioteca.md) | 14–23 según el sistema | Usar un lanzador como índice visual sin cambiar las rutas al azar. | Publicado |
| [25 · Respalda la microSD en imagen y verifica la copia en el NAS](capitulos/25-imagen-y-respaldo-nas.md) | 09 y 24 | Conservar el estado completo de la tarjeta y comprobar que llegó intacto a un segundo equipo. | Publicado |
| [26 · Verificación final, matriz de errores y glosario](capitulos/26-verifica-y-manten.md) | 12–25 según tu ruta | Mantener una bitácora que separe lo observado de lo pendiente. | Publicado |
| 27 · Respalda partidas por separado de la biblioteca | 14, 20 y 25 | Distingues partida guardada, estado rápido y archivo del juego; verificas la copia de una partida propia sin reemplazar el original. | Pendiente |
| 28 · Ensaya la recuperación en una microSD de repuesto | 09, 25 y 27 | Identificas el destino sin tocar la tarjeta original y verificas qué se pudo restaurar; sin tarjeta de repuesto, queda como lectura. | Pendiente |
| 29 · Comprueba qué se conserva antes y después de actualizar una aplicación | 18 y 27–28 | Comparas una muestra antes y después en un entorno de prueba y decides si conservar o revertir el cambio. | Pendiente |
| 30 · Prácticas fáciles: identifica tu ruta antes de tocar la consola | Ruta de las cuatro partes y 27–29 | Con casos ilustrados, eliges según modelo, adaptador y preparación; distingues almacenamiento, biblioteca, lanzador, partidas y tipos de respaldo. | Pendiente |
| 31 · Prácticas intermedias: comprueba una partida y su copia | 30 | Con material propio autorizado, registras qué ejecuta la consola, separas un problema de biblioteca de uno de guardado y compruebas una copia sin reemplazar el original. | Pendiente |
| 32 · Prácticas difíciles: ensaya una recuperación completa | 31 | En una microSD de repuesto ya identificada, ejecutas la recuperación de una muestra propia y conservas evidencia de arranque, lectura y partida; sin repuesto, solo maqueta. | Pendiente |

**Cierre práctico · 30–32.** Estos son los últimos capítulos de la ruta. Cada nivel presenta problemas distintos y trae dos documentos separados: **Pistas** y **Rectifica tu solución**. Los enunciados incluyen el resultado que se espera, pero no los pasos de la solución. Intenta resolver primero el ejercicio, consulta las pistas solo si te hacen falta y luego compara tu evidencia con la solución explicada. [Formato de las prácticas](../../PLAN-MAESTRO.md#cierre-práctico-de-cada-guía).

La etapa de aplicaciones es modular: puedes saltar una plataforma que no uses. Haz la primera prueba directamente en el emulador antes de incorporarla a RetroFlow. El cierre exige marcar qué verificaste, no completar todas las plataformas.

## Apoyo para cada capítulo

Los ejercicios complementarios de la ruta incluyen [pistas progresivas](PISTAS-3.0.md) y [rectificación](RECTIFICA-TU-SOLUCION-3.0.md). No son nuevos capítulos. Registra la diferencia entre lectura, ejecución y autonomía; los cierres prácticos conservan sus documentos originales.

## Evaluaciones acumulativas

Al cerrar cada módulo, resuelve un caso nuevo que combina los capítulos anteriores. [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación separada](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md). No se agregan capítulos ni se altera el recorrido. Las evaluaciones no certifican dominio profesional ni ejecución real sin evidencia.


## Recorrido de evaluación · 3.2

Comienza por la entrada indicada en la guía. Cada cierre conduce a una evaluación acumulativa con datos concretos y una segunda oportunidad de recuperación. La práctica diaria usa autonomía 0–4, y el cierre usa la rúbrica de 100; el nivel de ayuda se registra aparte. Leer no acredita ejecución.

[Matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.md) · [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación de recuperaciones individuales](RECTIFICA-REPASOS-INDIVIDUALES.md). Los repasos de cada capítulo son independientes y comienzan al estudiarlo; los de 7 y 30 días de cada módulo arrancan después del cierre correspondiente (04, 11, 24 o 26). El capítulo 12 es la entrada y tiene actividades propias, aunque su número sea mayor que el del cierre 04.

- 12 primero, después 01–04: [evaluación 01](EVALUACIONES-ACUMULATIVAS.md#módulo-01) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-01).
- 05–11: [evaluación 02](EVALUACIONES-ACUMULATIVAS.md#módulo-02) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-02).
- 13–24: [evaluación 03](EVALUACIONES-ACUMULATIVAS.md#módulo-03) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-03).
- 25–26: [evaluación 04](EVALUACIONES-ACUMULATIVAS.md#módulo-04) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-04).

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
