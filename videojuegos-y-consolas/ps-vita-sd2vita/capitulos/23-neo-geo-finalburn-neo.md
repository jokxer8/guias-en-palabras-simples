# 23 · Neo Geo y FBNeo: diagnostica BIOS, ROMset y CRC

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **versión y contenido autorizado** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

CRC es una comprobación de coincidencia de datos, no prueba origen autorizado ni seguridad.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Dos cajas pueden tener el mismo rótulo y distinto contenido. Un **ROMset** agrupa archivos que se esperan juntos; un **DAT** es la lista de referencia, no los archivos de juego. **CRC32** funciona aquí como un dato de comparación: ayuda a detectar diferencias, no verifica procedencia ni concede permisos. La práctica se limita a observar una muestra que tienes derecho a usar.

**Antes de empezar:** Ten RetroArch operativo, identifica el núcleo exacto y usa solo archivos que puedes utilizar legítimamente.

![ZIP → DAT de la versión → Resultado](../assets/23-neo-geo-finalburn-neo.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Dos ZIP con el mismo nombre pueden contener archivos distintos.

**¿Para qué?** Encontrar el componente que no coincide sin cambiar cinco cosas a la vez.

**¿Cómo?** Compara el DAT de esa versión, los nombres, el tamaño y los CRC32 de cada entrada.

**¿Cuándo usarlo?** Si FBNeo reconoce el juego pero dice que faltan archivos.

## En la práctica

**Primero identifica la máquina:** MVS es la familia arcade de cartuchos; AES es su variante doméstica. Neo Geo CD usa discos y otro flujo. Neo Geo Pocket es una portátil distinta. FinalBurn Neo y FB Alpha 2012 tampoco son intercambiables: cada núcleo y versión espera conjuntos concretos.

1. Anota la versión de FBNeo y el juego detectado. Si dice que faltan archivos para esa versión, no descomprimas el ZIP ni lo renombres al azar. Un *ROMset* agrupa imágenes de los chips que el núcleo espera; la *BIOS* aporta datos de la máquina base. Un juego dependiente puede necesitar además archivos del conjunto principal.
2. Identifica el **DAT oficial de la misma versión**. Es un inventario esperado, no un paquete de juegos. Abre tu ZIP en un gestor como WinRAR sin extraerlo, habilita la columna CRC32 si es necesario y compara nombre, tamaño y CRC de cada entrada. CRC32 ayuda a encontrar diferencias: no prueba autenticidad ni concede derechos sobre el archivo.
3. Si el gestor de ROMsets permite auditoría, ejecuta primero solo lectura sobre una copia. No elijas reconstruir o renombrar automáticamente antes de entender el informe. Conserva los ZIP y el original.
4. El proyecto organizó los archivos en `ux0:roms/neogeo/`. Un ZIP antiguo usado en NeoRAGEx no coincidía con lo esperado por el núcleo probado. Tras corregir la coincidencia de los componentes se ejecutó *Art of Fighting 2*. Algunos juegos individuales siguieron fallando: comprueba el conjunto de cada uno.

### Ejemplo del caso: qué comparamos dentro del ZIP

| Nombre de la entrada | CRC32 | Tamaño sin comprimir |
|---|---|---:|
| `sp-s3.sp1` | `91B64BE3` | 131 072 bytes |
| `sm1.sm1` | `94416D67` | 131 072 bytes |
| `sfix.sfix` | `C2EA0CFD` | 131 072 bytes |
| `000-lo.lo` | `5A86CFF2` | 131 072 bytes |

Los pares nombre/CRC/tamaño del caso coinciden con las declaraciones del [código fuente de MAME](https://github.com/mamedev/mame/blob/master/src/mame/snk/neogeo.cpp#L2093-L2215). Esta tabla no sustituye el DAT de la versión de FBNeo que tengas ni representa todas sus entradas.

**Qué debe verse:** que desaparezca el error de conjunto faltante para la muestra y que el juego responda. Si solo arranca uno, escribe «uno comprobado» y no «compatibilidad total». Fuentes: [FBNeo en Libretro](https://docs.libretro.com/library/fbneo/), [guía de arcade de Libretro](https://docs.libretro.com/guides/arcade-getting-started/), [FinalBurn Neo](https://github.com/finalburnneo/FBNeo).

### Práctica de lectura

Si el inventario indica una entrada y tu archivo tiene el mismo nombre y tamaño, pero el valor de comparación no coincide, ¿qué puedes concluir? Los nombres iguales no bastan para declarar compatibles los archivos. No cambies ni reemplaces el original para probar esa conclusión.

[← Capítulo 22](22-paquetes-licencias.md) · [Capítulo 24 →](24-retroflow-biblioteca.md)

## Comprueba tu autonomía

**Datos para las actividades:** Tabla de archivos de práctica inventados (no juegos): esperado A.txt CRC 1000, B.txt CRC 2000; observado A.txt CRC 1000, B.txt CRC 9000. Variante B ausente. Las cifras son etiquetas ficticias.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Compara una tabla ficticia con nombres y CRC diferentes, sin abrir archivos de juegos. | Tabla ficticia que contrasta campos nombre y CRC; identifica dónde hay diferencia sin obtener archivos. |
| Intermedia · transfiere | Distingue inventario esperado de los datos que realmente posees. | Esquema que separa inventario esperado y contenido poseído; anota límite de procedencia/autoridad. |
| Difícil · decide | Redacta un informe si falta un elemento: pendiente, sin descargar ni reconstruir materiales. | Informe con discrepancia, evidencia y condición de detención; no propone descargar ni reconstruir material. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-23) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-23).

**Recuperación activa:**

- **24 horas:** Dos archivos hipotéticos comparten nombre, uno tiene CRC distinto. Escribe una conclusión acotada sin afirmar contenido ni licencia.
- **7 días:** Aplica y combina. Tabla ficticia de archivos de texto: referencia A CRC H1, B H2, C H3; observado A H1, B H9, C no figura. Separa coincidencia, diferencia y ausencia; son etiquetas de prueba, no huellas de contenido comercial.
- **30 días:** Diagnostica y transfiere. Un informe afirma «tres nombres casi iguales, inventario correcto» aunque B tiene etiqueta CRC distinta y C no aparece. Reescribe la comparación por fila, explica qué puede decir una coincidencia y qué no prueba sobre origen/permiso, y decide cuándo detener el proceso documental.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-23). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](24-retroflow-biblioteca.md).
