# 12 · Identifica una PS Vita de fábrica o ya preparada

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **modelo y firmware** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

No toda consola tiene misma memoria; homebrew es software independiente, no implica autorización sobre contenido comercial.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Antes de tocar la consola

Antes de escoger un accesorio, necesitas saber qué consola tienes y qué almacenamiento ya funciona. El **modelo** identifica el equipo; el **firmware** es la versión del software del sistema. Hoy solo vas a mirar la carcasa y la pantalla de información y anotar lo que encuentres. No vas a instalar, formatear ni cambiar la consola.

**Antes de empezar:** Para esta comprobación solo necesitas la consola encendida, papel y, si existe, la tarjeta que ya funcionaba.

![Modelo → Versión → Punto de partida](../assets/12-antes-de-cambiar-la-consola.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** No perder una instalación que funciona al confundir un problema de almacenamiento con uno de firmware.

**¿Para qué?** Elegir la ruta correcta antes de cambiar archivos o comprar un adaptador.

**¿Cómo?** Anota modelo, versión exacta, medio que funciona y estado de los ajustes.

**¿Cuándo usarlo?** Antes de cambiar de tarjeta, actualizar o intentar recuperar una aplicación.

## En la práctica

### Lo primero no es instalar: es identificar

1. Lee el código **PCH** de la carcasa. La serie PCH-1000 original usa pantalla OLED y conector propietario; la PCH-2000 usa pantalla LCD, micro-USB y dispone de almacenamiento interno para el usuario con las condiciones que describe Sony. No asumas que ambas tienen las mismas opciones sin tarjeta Sony.
2. En **Ajustes → Sistema → Información del sistema**, anota la versión tal como aparece. *Firmware* es el software del sistema; *homebrew* es software independiente. VitaDeploy reúne herramientas de mantenimiento y VitaShell administra archivos. HENkaku, Ensō y YAMT no son equivalentes: describen, respectivamente, el entorno homebrew, su persistencia al arranque y la gestión de montajes.
3. Si la tarjeta original funciona y ya existe un entorno homebrew, conserva esa configuración y ve a [la ruta de almacenamiento](../README.md#parte-2--almacenamiento-y-sd2vita). Si nunca fue preparada, el punto de partida es la memoria admitida por Sony y sus herramientas oficiales. Una SD2Vita no sustituye automáticamente a la tarjeta Sony en una consola de fábrica. Esta guía no contiene instrucciones para explotar o modificar el firmware inicial ni para reparticionar la memoria interna.
4. Apaga del todo antes de retirar cualquier tarjeta. Si la consola pide formatear la original, cancela. Si no puedes confirmar qué entorno tienes, no pruebes métodos de otro firmware.

**Ejemplo del proyecto:** PS Vita 1000, versión que se mostró como `3.65 変革-2`, HENkaku/Ensō y YAMT ya presentes en la etapa de migración. Esa pantalla es una observación de ese equipo, no un requisito universal.

**Comprueba antes de avanzar:** escribe «de fábrica», «preparada con almacenamiento funcional» o «estado sin confirmar». Si no puedes identificarla, detente en la clasificación. [Manual de Sony: tipos de tarjetas](https://manuals.playstation.net/document/es/psvita/basic/media.html).

### Práctica de lectura

Dos personas anotan la misma versión de software. Una puede abrir contenido de la tarjeta que venía usando; la otra no ha revisado la tarjeta ni los ajustes. ¿Qué puede afirmar cada una sin cambiar nada? Distingue el dato observado (la versión) de lo que aún falta confirmar (el estado del almacenamiento).

[← Índice: elige tu recorrido](../README.md) · [Parte 2: almacenamiento →](../README.md#parte-2--almacenamiento-y-sd2vita) · [Aplicaciones si ya validaste la tarjeta →](13-apps-y-carpetas.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica tres fichas ficticias: de fábrica, preparada y desconocida. | Tres fichas clasificadas con una observación comprobada y una duda pendiente en cada una. |
| Intermedia · transfiere | Compara qué modelo y soporte declara cada ficha, sin modificar consola. | Tabla por modelo y soporte declarado; no transforma características de una familia en hechos de otra. |
| Difícil · decide | Explica qué detendría cualquier migración si no se sabe cuál es el medio funcional. | Condición de parada explícita, información necesaria para reconocer el medio y ausencia de cambios en consola. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-12) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-12).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre modelo y firmware sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.

[Anterior](11-preguntas-frecuentes.md).
