# Plan Maestro · Linux de 0 a profesional

[← Catálogo](../README.md) · [Índice de la serie](README.md) · [Carpeta de capítulos](capitulos/README.md)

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
| 13 · Gestiona usuarios y permisos compartidos | 07 y 11 | Una cuenta de práctica tiene el acceso previsto a una carpeta de laboratorio, sin privilegios innecesarios. | Pendiente |
| 14 · Configura y comprueba un servicio de laboratorio | 08, 09, 12 y 13 | Verificas el estado y el registro de un servicio local y puedes revertir el cambio sin exponerlo. | Pendiente |
| 15 · Programa y verifica un respaldo pequeño | 09, 11 y 14 | Compruebas cuándo corrió la tarea y restauras en una carpeta vacía el archivo que produjo. | Pendiente |
| 16 · Proyecto integrador: opera y recupera tu laboratorio | 11–15 | Presentas pruebas de estado, respaldo y recuperación en la VM sin tocar el equipo principal. | Pendiente |
| 17 · Aísla la causa de un servicio local que no responde | 09, 12 y 14–16 | Separas proceso, escucha y configuración mediante consultas de solo lectura en la VM. | Pendiente |
| 18 · Documenta el incidente y comprueba la recuperación | 15–17 | Dejas una cronología reproducible, documentas la corrección y verificas que se sostuvo tras reiniciar la VM. | Pendiente |

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta serie, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

**Rutas aparte:** la instalación física y las reparaciones de hardware dependen del modelo. No son requisitos para seguir la ruta en VM. Se documentarán como prácticas opcionales cuando tengan respaldo y criterios de recuperación.
