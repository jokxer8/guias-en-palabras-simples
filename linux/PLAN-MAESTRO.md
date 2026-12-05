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

## Secuencia publicada · 12 capítulos

| Capítulo | De dónde vienes | Qué debes poder comprobar |
|---|---|---|
| [01 · ¿Qué es Linux y dónde lo usas?](capitulos/01-que-es-linux.md) | Ningún capítulo previo. | Distingues núcleo, distribución y escritorio con un ejemplo. |
| [02 · Elige y prueba Linux sin instalarlo](capitulos/02-elige-y-prueba-linux.md) | [01](capitulos/01-que-es-linux.md) | Puedes justificar tu elección. Si no probaste periféricos, quedan «no probados». |
| [03 · Descarga y verifica tu ISO antes de usarla](capitulos/03-descarga-y-verifica-la-iso.md) | [02](capitulos/02-elige-y-prueba-linux.md) | Anotas el nombre de la ISO, firma verificada y huella coincidente. |
| [04 · Instala Linux en una máquina virtual y comprueba que arranca](capitulos/04-instala-linux-en-una-maquina-virtual.md) | [03](capitulos/03-descarga-y-verifica-la-iso.md) | Ubuntu arranca sin la ISO y `Documentos/prueba.txt` permanece tras reiniciar. |
| [05 · Identifica un dispositivo que Linux no reconoce](capitulos/05-identifica-un-dispositivo.md) | [02](capitulos/02-elige-y-prueba-linux.md), [04](capitulos/04-instala-linux-en-una-maquina-virtual.md) | Distingues lo que el sistema detecta de lo que realmente funciona. |
| [06 · Encuentra tus archivos y actualiza tus aplicaciones](capitulos/06-archivos-y-actualizaciones.md) | [04](capitulos/04-instala-linux-en-una-maquina-virtual.md) | Abres el mismo archivo desde el escritorio y la terminal y distingues actualizar de cambiar de versión. |
| [07 · Entiende los permisos de un archivo](capitulos/07-permisos-de-un-archivo.md) | [06](capitulos/06-archivos-y-actualizaciones.md) | Retiras y recuperas un permiso de escritura sin cambiar el archivo original. |
| [08 · Distingue un proceso de un servicio](capitulos/08-procesos-y-servicios.md) | [04](capitulos/04-instala-linux-en-una-maquina-virtual.md), [06](capitulos/06-archivos-y-actualizaciones.md) | Registras un PID y el estado del servicio sin detenerlo ni reiniciarlo. |
| [09 · Lee los registros antes de diagnosticar](capitulos/09-lee-registros.md) | [08: procesos y servicios](capitulos/08-procesos-y-servicios.md) | Anotas hora, unidad y mensaje o indicas por qué no pudiste leerlo. |
| [10 · Instala y retira un paquete de práctica](capitulos/10-instala-y-retira-un-paquete.md) | [06: archivos y actualizaciones](capitulos/06-archivos-y-actualizaciones.md) y [07: permisos](capitulos/07-permisos-de-un-archivo.md) | Distingues el estado del paquete, la versión candidata y tus propios archivos. |
| [11 · Comprueba espacio y recupera una copia](capitulos/11-comprueba-espacio-y-recupera-una-copia.md) | [06](capitulos/06-archivos-y-actualizaciones.md) y [07](capitulos/07-permisos-de-un-archivo.md) | El original y el restaurado coinciden; el original permanece intacto. |
| [12 · Entiende la red de tu máquina virtual](capitulos/12-entiende-la-red-de-tu-maquina-virtual.md) | [04](capitulos/04-instala-linux-en-una-maquina-virtual.md) y [05](capitulos/05-identifica-un-dispositivo.md) | Registra interfaz, dirección y ruta, o qué dato no aparece. |

**Si no puedes comprobarlo:** vuelve al requisito enlazado. Si hiciste la práctica como lectura, anota «solo lectura» y qué entendiste; no lo cuentes como ejecución. En esta serie, «publicado» indica que el capítulo está disponible, no que alguien haya completado la práctica.

## Siguiente tramo: todavía no publicado

Los números indican el orden propuesto, no una fecha. Se publican cuando existe una práctica segura y una forma de reconocer el resultado. Si un tema exige algo que aún no está explicado, se prepara primero ese requisito.

| Capítulo previsto | Tema | Base publicada o prevista | Evidencia para darlo por listo |
|---|---|---|---|
| 13 | Gestiona usuarios y permisos compartidos | 07 | Verificas el acceso con una cuenta de laboratorio sin darle privilegios innecesarios. |
| 14 | Configura y comprueba un servicio de laboratorio | 08, 09 y 13 | Observas estado y registro, y puedes revertir la configuración. |
| 15 | Programa y verifica un respaldo pequeño | 09, 11 y 14 | Puedes comprobar cuándo corrió y restaurar lo que produjo. |
| 16 | Proyecto integrador: opera y recupera tu laboratorio | 11–15 | Presentas evidencias de cambios, estado, respaldo y recuperación. |

**Rutas aparte:** la instalación física y las reparaciones de hardware dependen del modelo. No son requisitos para seguir la ruta en VM. Se documentarán como prácticas opcionales cuando tengan respaldo y criterios de recuperación.
