# 12 · Identifica una PS Vita de fábrica o ya preparada

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Imagina que te entregan una consola o una foto de su carcasa. ¿Qué datos podrías anotar sin saber aún cómo funciona? No hace falta conocer la tecnología: comienza con lo que ves y lo que no puedes confirmar.

No toda consola tiene misma memoria; homebrew es software independiente, no implica autorización sobre contenido comercial.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Antes de tocar la consola

Antes de escoger un accesorio, necesitas saber qué consola tienes y qué almacenamiento ya funciona. El **modelo** identifica el equipo; el **firmware** es la versión del software del sistema. Hoy vas a interpretar fichas ficticias de carcasa e información del sistema, sin necesidad de consola. No vas a instalar, formatear ni cambiar la consola.

**Antes de empezar:** Para la práctica solo necesitas papel y las tres fichas bajo «Comprueba tu autonomía». La observación de una consola ya accesible es opcional, separada y solo con autorización; no conectes, retires ni modifiques tarjetas.

![Modelo → Versión → Punto de partida](../assets/12-antes-de-cambiar-la-consola.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** No perder una instalación que funciona al confundir un problema de almacenamiento con uno de firmware.

**¿Para qué?** Elegir la ruta correcta antes de cambiar archivos o comprar un adaptador.

**¿Cómo?** Anota modelo, versión exacta, medio que funciona y estado de los ajustes.

**¿Cuándo usarlo?** Antes de cambiar de tarjeta, actualizar o intentar recuperar una aplicación.

## En la práctica

### Lo primero no es instalar: es identificar

Las siguientes referencias describen qué información podría observar un responsable autorizado en un equipo ya accesible. Para este recorrido educativo utiliza las fichas; no realices los pasos físicamente.

1. Lee el código **PCH** de la carcasa. La serie PCH-1000 original usa pantalla OLED y conector propietario; la PCH-2000 usa pantalla LCD, micro-USB y dispone de almacenamiento interno para el usuario con las condiciones que describe Sony. No asumas que ambas tienen las mismas opciones sin tarjeta Sony.
2. En **Ajustes → Sistema → Información del sistema**, anota la versión tal como aparece. *Firmware* es el software del sistema; *homebrew* es software independiente. VitaDeploy reúne herramientas de mantenimiento y VitaShell administra archivos. HENkaku, Ensō y YAMT no son equivalentes: describen, respectivamente, el entorno homebrew, su persistencia al arranque y la gestión de montajes.
3. Si la tarjeta original funciona y ya existe un entorno homebrew, conserva esa configuración y ve a [la ruta de almacenamiento](../README.md#parte-2--almacenamiento-y-sd2vita). Si nunca fue preparada, el punto de partida es la memoria admitida por Sony y sus herramientas oficiales. Una SD2Vita no sustituye automáticamente a la tarjeta Sony en una consola de fábrica. Esta guía no contiene instrucciones para explotar o modificar el firmware inicial ni para reparticionar la memoria interna.
4. Si una ficha informa de una solicitud de formato o de un entorno no confirmado, detén cualquier intervención. Durante este capítulo no retires tarjetas ni cambies firmware.

**Ejemplo del proyecto:** PS Vita 1000, versión que se mostró como `3.65 変革-2`, HENkaku/Ensō y YAMT ya presentes en la etapa de migración. Esa pantalla es una observación de ese equipo, no un requisito universal.

**Comprueba antes de avanzar:** escribe «de fábrica», «preparada con almacenamiento funcional» o «estado sin confirmar». Si no puedes identificarla, detente en la clasificación. [Manual de Sony: tipos de tarjetas](https://manuals.playstation.net/document/es/psvita/basic/media.html).

### Práctica de lectura

Dos personas anotan la misma versión de software. Una puede abrir contenido de la tarjeta que venía usando; la otra no ha revisado la tarjeta ni los ajustes. ¿Qué puede afirmar cada una sin cambiar nada? Distingue el dato observado (la versión) de lo que aún falta confirmar (el estado del almacenamiento).

[← Índice: elige tu recorrido](../README.md) · [Parte 2: almacenamiento →](../README.md#parte-2--almacenamiento-y-sd2vita) · [Aplicaciones si ya validaste la tarjeta →](13-apps-y-carpetas.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** A: PCH-1000, firmware 3.73 declarado, responsable confirma de fábrica, memoria oficial reconocida. B: PCH-2000, firmware 3.65 declarado, configuración previa y tarjeta oficial reconocida, asignación no anotada. C: modelo sin identificar, versión no anotada, soporte desconocido, sin información del historial. Tres fichas enteramente ficticias.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica tres fichas ficticias: de fábrica, preparada y desconocida. | Tres fichas clasificadas con una observación comprobada y una duda pendiente en cada una. |
| Intermedia · transfiere | Compara qué modelo y soporte declara cada ficha, sin modificar consola. | Tabla por modelo y soporte declarado; no transforma características de una familia en hechos de otra. |
| Difícil · decide | Explica qué detendría cualquier migración si no se sabe cuál es el medio funcional. | Condición de parada explícita, información necesaria para reconocer el medio y ausencia de cambios en consola. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-12) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-12).

**Recuperación activa:**

- **24 horas:** Una cuarta ficha PCH-2000 con versión declarada, pero sin medio identificado: clasifícala y di qué falta antes de continuar.
- **7 días:** Aplica y combina. Fichas D: PCH-1000, versión 3.70 anotada, responsable confirma de fábrica; E: PCH-2000, versión 3.70 anotada, historial y medio desconocidos. Escribe una tabla de modelo, versión, preparación y dato pendiente. Decide cuál de las dos permite afirmar que la consola está de fábrica.
- **30 días:** Diagnostica y transfiere. Un informe de recepción afirma «Las dos consolas de versión 3.70 están preparadas para SD2Vita». Corrige la afirmación usando las fichas D y E; redacta una pregunta distinta para el responsable de cada consola y una condición que detendría cualquier cambio.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-12). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

**Punto de entrada de la guía:** conserva esta primera ficha; todavía no necesitas haber estudiado ningún otro capítulo. Continúa con 01–04 para relacionar identificación, modelo y almacenamiento; al terminar el 04 realiza la evaluación acumulativa del módulo 01. Si llegaste desde 11, utilízala también como comprobación antes de continuar el mantenimiento documental.

[Volver a preguntas frecuentes (solo si ya recorriste 01–11)](11-preguntas-frecuentes.md).


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](01-introduccion.md).
