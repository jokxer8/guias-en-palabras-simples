# Plan Maestro · Linux de 0 a profesional

[← Catálogo](../../README.md) · [Índice de la serie](README.md) · [Carpeta de capítulos](capitulos/README.md)

## Empieza aquí

Los capítulos 01 y 02 se pueden leer sin instalar nada. Para el laboratorio publicado se usa Ubuntu Desktop en una máquina virtual compatible. Si no tienes equipo o permisos para crearla, usa las maquetas y anota «solo lectura»; no toques los discos del equipo para seguir.

**Objetivo:** Pasar de entender qué es Linux a operar un laboratorio propio y diagnosticar problemas sencillos sin aplicar cambios a ciegas. La ruta de administración continúa en los capítulos planificados.

Sigue 01 → 08. En 02 completa la ficha; si harás la prueba con USB, verifica primero la ISO en 03 y vuelve a 02. La ruta en VM continúa de 03 a 04.

## Etapas y señales para avanzar

| Capítulos | Etapa | Señal de que puedes continuar |
|---|---|---|
| 01–02 | Entiende y elige | Puedes explicar qué es una distribución y escoger una para tus necesidades. |
| 03–04 | Prepara un laboratorio seguro | Verificas una ISO y arrancas Ubuntu desde su disco virtual; la prueba USB de 02 es opcional y se hace después de 03. |
| 05–06 | Reconoce tu entorno y tus archivos | Sabes qué ve la VM, dónde está tu archivo y cómo revisar actualizaciones. |
| 07–10 | Observa antes de cambiar | Practicas permisos, consultas estado y registros, y pruebas un paquete en una VM. |
| 11–12 | Capacidad y red de la VM | Restauras una copia y lees la configuración de red sin cambiarla. |
| 13–16 | Administra y recupera el laboratorio | Practicas acceso, servicios y respaldos programados. |
| 17–18 | Diagnostica y documenta | Aíslas una causa y registras qué confirma la recuperación. |

## Recorrido capítulo a capítulo

La tabla combina capítulos disponibles y próximos capítulos en el orden de aprendizaje. **Pendiente** significa planificado, sin archivo ni fecha comprometida; **Publicado** significa que el capítulo está accesible, no que el lector ya hizo la práctica.

| Capítulo | De dónde vienes | Qué debes poder comprobar | Estado |
|---|---|---|---|
| [01 · ¿Qué es Linux y dónde lo usas?](capitulos/01-que-es-linux.md) | Ningún capítulo previo. | Distingues núcleo, distribución y escritorio con un ejemplo. | Publicado |
| [02 · Elige y prueba Linux sin instalarlo](capitulos/02-elige-y-prueba-linux.md) | [01](capitulos/01-que-es-linux.md) | Puedes justificar tu elección. Si no probaste periféricos, quedan «no probados». | Publicado |
| [03 · Descarga y verifica tu ISO antes de usarla](capitulos/03-descarga-y-verifica-la-iso.md) | [02](capitulos/02-elige-y-prueba-linux.md) | Anotas el nombre de la ISO, firma verificada y huella coincidente. | Publicado |
| [04 · Instala Linux en una máquina virtual y comprueba que arranca](capitulos/04-instala-linux-en-una-maquina-virtual.md) | [03](capitulos/03-descarga-y-verifica-la-iso.md) | Ubuntu arranca sin la ISO y `Documentos/prueba.txt` permanece tras reiniciar. | Publicado |
| [05 · Identifica un dispositivo que Linux no reconoce](capitulos/05-identifica-un-dispositivo.md) | [02](capitulos/02-elige-y-prueba-linux.md), [04](capitulos/04-instala-linux-en-una-maquina-virtual.md) | Distingues lo que el sistema detecta de lo que realmente funciona. | Publicado |
| [06 · Encuentra tus archivos y actualiza tus aplicaciones](capitulos/06-archivos-y-actualizaciones.md) | [04](capitulos/04-instala-linux-en-una-maquina-virtual.md) | Abres el mismo archivo desde el escritorio y la terminal y distingues actualizar de cambiar de versión. | Publicado |
| [07 · Entiende los permisos de un archivo](capitulos/07-permisos-de-un-archivo.md) | [06](capitulos/06-archivos-y-actualizaciones.md) | Retiras y recuperas un permiso de escritura sin cambiar el archivo original. | Publicado |
| [08 · Distingue un proceso de un servicio](capitulos/08-procesos-y-servicios.md) | [04](capitulos/04-instala-linux-en-una-maquina-virtual.md), [06](capitulos/06-archivos-y-actualizaciones.md) | Registras un PID y el estado del servicio sin detenerlo ni reiniciarlo. | Publicado |
| [09 · Lee los registros antes de diagnosticar](capitulos/09-lee-registros.md) | [08: procesos y servicios](capitulos/08-procesos-y-servicios.md) | Anotas hora, unidad y mensaje o indicas por qué no pudiste leerlo. | Publicado |
| [10 · Instala y retira un paquete de práctica](capitulos/10-instala-y-retira-un-paquete.md) | [06: archivos y actualizaciones](capitulos/06-archivos-y-actualizaciones.md) y [07: permisos](capitulos/07-permisos-de-un-archivo.md) | Distingues el estado del paquete, la versión candidata y tus propios archivos. | Publicado |
| [11 · Comprueba espacio y recupera una copia](capitulos/11-comprueba-espacio-y-recupera-una-copia.md) | [06](capitulos/06-archivos-y-actualizaciones.md) y [07](capitulos/07-permisos-de-un-archivo.md) | El original y el restaurado coinciden; el original permanece intacto. | Publicado |
| [12 · Entiende la red de tu máquina virtual](capitulos/12-entiende-la-red-de-tu-maquina-virtual.md) | [04](capitulos/04-instala-linux-en-una-maquina-virtual.md) y [05](capitulos/05-identifica-un-dispositivo.md) | Registra interfaz, dirección y ruta, o qué dato no aparece. | Publicado |
| [13 · Gestiona usuarios y permisos compartidos](capitulos/13-gestiona-usuarios-y-permisos-compartidos.md) | 07 y 11 | Una cuenta de práctica tiene el acceso previsto a una carpeta de laboratorio, sin privilegios innecesarios. | Publicado |
| [14 · Configura y comprueba un servicio de laboratorio](capitulos/14-configura-y-comprueba-un-servicio-de-laboratorio.md) | 08, 09, 12 y 13 | Verificas el estado y el registro de un servicio local y puedes revertir el cambio sin exponerlo. | Publicado |
| [15 · Programa y verifica un respaldo pequeño](capitulos/15-programa-y-verifica-un-respaldo-pequeno.md) | 09, 11 y 14 | Compruebas cuándo corrió la tarea y restauras en una carpeta vacía el archivo que produjo. | Publicado |
| [16 · Proyecto integrador: opera y recupera tu laboratorio](capitulos/16-opera-y-recupera-tu-laboratorio.md) | 11–15 | Presentas pruebas de estado, respaldo y recuperación en la VM sin tocar el equipo principal. | Publicado |
| [17 · Aísla la causa de un servicio local que no responde](capitulos/17-aisla-la-causa-de-un-servicio-local.md) | 09, 12 y 14–16 | Separas proceso, escucha y configuración mediante consultas de solo lectura en la VM. | Publicado |
| [18 · Documenta el incidente y comprueba la recuperación](capitulos/18-documenta-y-comprueba-la-recuperacion.md) | 15–17 | Dejas una cronología reproducible, documentas la corrección y verificas que se sostuvo tras reiniciar la VM. | Publicado |
| [19 · Prácticas fáciles: reconoce y revisa tu entorno](capitulos/19-practicas-faciles-reconoce-y-revisa-tu-entorno.md) | 01–18 · Ruta base | En una VM, recorres distribución, archivos, permisos, paquetes, procesos, espacio, red y registros con consultas breves; distingues lo leído de lo ejecutado. | Publicado |
| [20 · Prácticas intermedias: prepara una carpeta compartida y recupera sus datos](capitulos/20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md) | 19 | Con cuentas y archivos de prueba, compruebas el acceso previsto, una copia programada y su restauración en otra carpeta. | Publicado |
| [21 · Prácticas difíciles: recupera un servicio de laboratorio](capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md) | 20 | En una VM aislada, diferencias reparación guiada de diagnóstico independiente: identificas una causa desconocida en un caso preparado por otra persona, recuperas el servicio y verificas registros, datos y persistencia. | Publicado |

**Cierre práctico · 19–21.** Estos son los últimos capítulos de la ruta. Cada nivel presenta problemas distintos y trae dos documentos separados: **Pistas** y **Rectifica tu solución**. Los enunciados describen la aceptación, no los pasos de la solución. En el capítulo 21 se distingue explícitamente el laboratorio guiado de la evaluación independiente; el cierre editorial no certifica competencia profesional ni aprendizaje observado. Intenta resolver primero el ejercicio, consulta las pistas solo si te hacen falta y luego compara tu evidencia con la solución explicada. [Formato de las prácticas](../../PLAN-MAESTRO.md#cierre-práctico-de-cada-guía).

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta serie, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

**Rutas aparte:** la instalación física y las reparaciones de hardware dependen del modelo. No son requisitos para seguir la ruta en VM. Se documentarán como prácticas opcionales cuando tengan respaldo y criterios de recuperación.

## Apoyo para cada capítulo

Los ejercicios complementarios de la ruta incluyen [pistas progresivas](PISTAS-3.0.md) y [rectificación](RECTIFICA-TU-SOLUCION-3.0.md). No son nuevos capítulos. Registra la diferencia entre lectura, ejecución y autonomía; los cierres prácticos conservan sus documentos originales.

## Evaluaciones acumulativas

Al cerrar cada módulo, resuelve un caso nuevo que combina los capítulos anteriores. [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación separada](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md). No se agregan capítulos ni se altera el recorrido. Las evaluaciones no certifican dominio profesional ni ejecución real sin evidencia.


## Recorrido de evaluación · 3.2

Comienza por la entrada indicada en la guía. Cada cierre conduce a una evaluación acumulativa con datos concretos y una segunda oportunidad de recuperación. La práctica diaria usa autonomía 0–4, y el cierre usa la rúbrica de 100; el nivel de ayuda se registra aparte. Leer no acredita ejecución.

[Matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.md) · [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md)

- 01–02: [evaluación 01](EVALUACIONES-ACUMULATIVAS.md#módulo-01) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-01).
- 03–04: [evaluación 02](EVALUACIONES-ACUMULATIVAS.md#módulo-02) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-02).
- 05–06: [evaluación 03](EVALUACIONES-ACUMULATIVAS.md#módulo-03) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-03).
- 07–10: [evaluación 04](EVALUACIONES-ACUMULATIVAS.md#módulo-04) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-04).
- 11–12: [evaluación 05](EVALUACIONES-ACUMULATIVAS.md#módulo-05) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-05).
- 13–16: [evaluación 06](EVALUACIONES-ACUMULATIVAS.md#módulo-06) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-06).
- 17–21: [evaluación 07](EVALUACIONES-ACUMULATIVAS.md#módulo-07) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-07).

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.

Los capítulos anteriores al cierre de su tramo tienen repasos individuales con fichas ficticias de 7 y 30 días. Las [rectificaciones de esos repasos](REPASOS-INDIVIDUALES-RECTIFICACION.md) se consultan después del intento; los repasos acumulativos se reservan para sus siete cierres respectivos. No se exige completar capítulos futuros para recuperar lo aprendido en un capítulo ya estudiado.
