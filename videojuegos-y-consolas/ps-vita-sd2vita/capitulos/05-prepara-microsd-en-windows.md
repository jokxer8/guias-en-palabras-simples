# 05 · Prepara la microSD nueva en Windows

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** Haz primero el respaldo del capítulo 07, sección 1. Solo se prepara la tarjeta nueva. Consulta: [04](04-almacenamiento.md) y [07, sección 1](07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar).

![Identifica la nueva → Prepara el medio → Comprueba exFAT](../assets/05-prepara-microsd-en-windows.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Que Windows abra el volumen no implica que el controlador de Vita lo monte.
- **¿Para qué?** Distinguir el sistema de archivos de la tabla de particiones.
- **¿Cómo?** Verifica letra, tamaño y formato de la nueva sin borrar la original.
- **¿Cuándo usarlo?** Cuando tienes una tarjeta nueva y ya identificaste el controlador.

> [!CAUTION]
> **Primero el respaldo.** Si aún no comprobaste una copia de la original fuera de ambas tarjetas, ve a la [sección 1 del capítulo 07](07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar). Vuelve aquí solo después de verificar el respaldo.
>
> **Solo la tarjeta nueva.** Escribir una imagen o formatear borra datos. Retira la tarjeta original del lector antes de abrir herramientas de escritura; cancela si no puedes identificar el destino con certeza.

## Escoge el procedimiento según el controlador

| Ruta | Qué prepara | Alcance documentado |
|---|---|---|
| Formateo normal de Windows | Crea exFAT en el volumen seleccionado; no demuestra que el esquema de particiones sea correcto. | No basta para diagnosticar por sí solo una tarjeta que no monta. |
| Imagen de inicialización + exFAT | Sobrescribe el inicio del medio; después se crea el sistema de archivos. | [Procedimiento Windows documentado para StorageMgr](https://vita.hacks.guide/storage-format-%28windows%29.html). |
| TexFAT de VitaDeploy | Variante transaccional de exFAT que se prepara desde la consola. | [Ruta documentada para YAMT](https://vita.hacks.guide/yamt.html). No es igual a elegir exFAT en Windows. |

En el caso de la guía, el propietario reportó que la preparación en Windows le funcionó con YAMT. Es una observación de esa instalación, no una garantía para todas. Para una consola con YAMT, prioriza su ruta documentada si las herramientas ya están disponibles. Si Windows no puede leer una tarjeta de la Vita, cancela cualquier aviso de formato y usa VitaShell/FTP para leer archivos.

## Si ya tienes YAMT y VitaDeploy

Con la original guardada y solo la nueva dentro del adaptador, abre VitaDeploy desde el almacenamiento desde el cual ya sea accesible. En **Miscellaneous → Format a storage device**, verifica **Target: SD2Vita** y **Filesystem: TexFAT** antes de confirmar. Si al cambiar de tarjeta VitaDeploy desaparece, vuelve a la original: no selecciones otro destino para salir del paso. Si Windows no puede montar el resultado, **no aceptes el formato que ofrece Windows**. Antes de escribir archivos, sigue la [comprobación del destino en el capítulo 07](07-migra-tu-instalacion.md#2-elige-la-ruta-para-copiar-a-la-nueva). VitaShell solo sirve para la copia de vuelta si puede abrirse sin la tarjeta original y la Vita ha montado la nueva.

## Ruta de Windows con Win32 Disk Imager

1. Guarda y verifica el respaldo fuera de ambas tarjetas. Retira la original. Conecta solo la nueva y compara qué disco aparece por capacidad y letra en Administración de discos.
2. Si Win32 Disk Imager no inicia, prueba el diagnóstico del capítulo 06 antes de cambiar el medio. En Win32 Disk Imager elige `zzBlank.img` en **Image File** y la letra de la nueva en **Device**. No uses imágenes de procedencia desconocida.
3. Vuelve a comparar letra y capacidad. Solo después selecciona **Write** y confirma. Cierra Win32 Disk Imager al terminar. `Write` escribe sobre la tarjeta, no crea un respaldo.
4. Identifica nuevamente la tarjeta. Si Administración de discos pide inicializar ese **disco nuevo**, usa **MBR** y no **GPT** para esta ruta. MBR y GPT organizan las particiones; exFAT indica cómo se guardan archivos dentro del volumen. Comprueba en **Propiedades del disco físico → Volúmenes** que el estilo sea MBR. Si no coincide, detente antes de convertir. Si muestra solo espacio sin asignar, no intentes formatear otra letra: vuelve a identificar la unidad y sigue el procedimiento del controlador.
5. En el volumen nuevo, elige **exFAT**. La guía de Windows de StorageMgr especifica **64 KB de unidad de asignación para 256 GB o más**; no lo conviertas en una exigencia general de Sony o YAMT. Una unidad de asignación es el bloque mínimo de espacio que usa el sistema para guardar archivos.
6. Reabre el volumen en el Explorador, comprueba la capacidad y crea, abre y borra un archivo de prueba. Si sospechas de la capacidad anunciada, una prueba completa con H2testw en la tarjeta nueva vacía puede detectar errores que no aparezcan con un archivo pequeño.

Si Windows pide inicializar un dispositivo con datos, se pierde la letra, el tamaño no coincide o hay un error de escritura, no sigas a ciegas. Vuelve a identificar el medio antes de cualquier cambio.

## Comprueba que lo entendiste

Verifica letra, tamaño y formato de la nueva sin borrar la original. Si algo no coincide, anota el punto exacto antes de pasar al siguiente paso.

**Siguiente paso de práctica:** si la nueva está preparada, [confirma dónde copiar el respaldo](07-migra-tu-instalacion.md#2-elige-la-ruta-para-copiar-a-la-nueva). Si Win32 Disk Imager no abre, revisa primero [el diagnóstico del 06](06-google-drive-y-win32-disk-imager.md).

**Lectura por número:** [← Anterior: 04](04-almacenamiento.md) · [Siguiente: 06 →](06-google-drive-y-win32-disk-imager.md)
