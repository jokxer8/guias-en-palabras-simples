# 05 · Prepara la microSD nueva en Windows

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **montaje y respaldo previo** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

La ruta de preparación depende de la configuración ya existente; elegir destino incorrecto puede borrar datos. Solo lectura.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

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

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Original 64 GB, nueva 128 GB, copia fuera de ambas sin comprobación. Maquetas D: y E: muestran 128 GB ambos; sin identificación independiente.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica una ficha con tarjeta original 64 GB y nueva 128 GB sin conectarlas. | Ficha distingue capacidad, función y referencia de copia de ambos medios sin conectar ninguno. |
| Intermedia · transfiere | Compara dos capturas hipotéticas de discos con igual tamaño y letras distintas; explica qué falta. | Dos capturas hipotéticas comparadas; explica qué dato adicional permitiría distinguir el destino sin escribir. |
| Difícil · decide | Elabora una lista de controles y condición de cancelación si el respaldo no está comprobado. | Lista de controles previos y condición inequívoca de cancelación; la actividad no realiza formatos. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-05) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-05).

**Recuperación activa:**

- **24 horas:** Dos fichas nuevas de 64 GB y copia sin conteo: decide qué falta antes de cualquier operación.
- **7 días:** Aplica y combina. Maqueta A primera tarjeta 64 GB/etiqueta «Original»; B 64 GB/«Nueva»; respaldo externo informado con cantidad de archivos desconocida. Compara lo que aportan tamaño y etiqueta y decide qué controles faltan antes de considerar preparado el destino.
- **30 días:** Diagnostica y transfiere. Un nuevo inventario asigna D: a la original y E: a otra tarjeta, pero al reabrirlo D: y E: intercambiaron sus letras. El respaldo se declara completo sin comprobación. Redacta una orden de trabajo corregida que deje registrada identificación independiente, respaldo esperado, parada y qué se conserva.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-05). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Tras haber revisado §1 del respaldo, vuelve a §2 de 07 solo como recorrido documental. [Siguiente lectura →](07-migra-tu-instalacion.md).
