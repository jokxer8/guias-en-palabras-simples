# 04 · Entiende ux0 y los puntos de montaje

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **modelo y controlador** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Punto de montaje es nombre lógico de un almacenamiento; puede apuntar a medios distintos.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Una dirección en pantalla y una tarjeta en la mano no son la misma cosa. El **punto de montaje** es el nombre bajo el que el sistema te muestra el contenido de un medio. Piensa en una caja con una etiqueta: si alguien coloca la etiqueta en otra caja, cambia lo que encuentras al abrirla, no lo que hay en la caja anterior. Hoy vas a observar esa diferencia sin cambiar ajustes.

**Antes de empezar:** En la consola que ya funciona, mira la asignación de almacenamiento sin cambiarla. Consulta: [03](03-consola-y-firmware.md).

![microSD original → YAMT → ux0: principal](../assets/04-almacenamiento.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Dos tarjetas pueden ocupar el mismo punto de montaje en momentos distintos.
- **¿Para qué?** Distinguir la tarjeta física del nombre con que la consola la muestra.
- **¿Cómo?** Identifica qué unidad contiene tus aplicaciones.
- **¿Cuándo usarlo?** Cuando cambia el contenido visible tras sustituir la tarjeta.

## Dónde están realmente las aplicaciones

Montar una unidad es asignar un nombre al que el sistema puede acceder. El nombre no es el disco: si cambias lo que apunta a **ux0:**, la consola empieza a buscar los archivos en otro lugar.

| Nombre | Significado práctico |
|---|---|
| `ux0:` | Almacenamiento principal de usuario. Aquí suele estar el contenido de las aplicaciones. |
| `uma0:` | Punto de montaje adicional, según la configuración. |
| `ur0:` | Almacenamiento interno del sistema, distinto de la microSD. No lo borres ni lo sustituyas. |
| `imc0:` | Nombre asociado al almacenamiento interno de usuario cuando está disponible y se monta así. |

**Configuración comunicada para este caso:** YAMT activado, `ux0:` asignado a SD2Vita y `uma0:` a Memory Card. Los valores de otra Vita pueden variar. En una primera transferencia entre la memoria Sony y SD2Vita, la [documentación comunitaria de YAMT](https://vita.hacks.guide/yamt.html) usa **Default** de forma temporal para mantener el origen como principal. No hace falta imitar ese ajuste si estás sustituyendo una microSD ya funcional por otra con la misma copia.

## Comprueba que lo entendiste

En papel, imagina que la etiqueta de almacenamiento principal ayer correspondía a una tarjeta con tus partidas y hoy a otra vacía. Predice qué verías en pantalla y explica por qué eso no prueba que se borraron las partidas de la anterior.

**Siguiente paso de práctica:** con el origen identificado, [respalda la original](07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar). Todavía no formatees.

**Lectura por número:** [← Anterior: 03](03-consola-y-firmware.md) · [Siguiente: 05 →](05-prepara-microsd-en-windows.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Dos asignaciones ficticias: ux0: tarjeta oficial 16 GB o ux0: microSD 64 GB; segunda ficha dice ux0: 16 GB aunque esperaba 64 GB.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Dibuja dos posibles asignaciones y señala lo que debe confirmarse. | Dos esquemas de medio físico y punto de montaje, cada uno marcado como hipotético. |
| Intermedia · transfiere | Con dos capacidades ficticias, explica por qué el nombre `ux0:` solo no identifica la tarjeta. | Dos fichas que contrastan nombre y capacidad, con limitación explícita de cada dato como identificador. |
| Difícil · decide | Decide qué evidencia pedir antes de copiar si hay discrepancia entre asignación y capacidad. | Lista de comprobaciones previas a copiar y decisión si asignación y capacidad no coinciden. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-04) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-04).

**Recuperación activa:**

- **24 horas:** Dos fichas ux0: declaran 32 GB pero medios distintos. Explica por qué la capacidad no autoriza identificarlos como el mismo.
- **7 días:** resuelve [el caso de recuperación del módulo 01](../EVALUACIONES-ACUMULATIVAS.md#recuperación-01) cuando hayas terminado el tramo (si aún no, repite primero la actividad de 24 horas).
- **30 días:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-01) cuando tengas sus requisitos; antes de terminar el tramo, conserva el repaso de 24 horas. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 01. Intenta [la evaluación acumulativa del módulo 01](../EVALUACIONES-ACUMULATIVAS.md#módulo-01) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-01) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente lectura: respaldo antes de preparar otro medio →](07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar).
