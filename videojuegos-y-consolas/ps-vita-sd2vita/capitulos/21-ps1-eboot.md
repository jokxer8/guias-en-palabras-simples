# 21 · PlayStation 1: identifica EBOOT.PBP y los datos dañados

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **interfaz y archivos autorizados** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Nombre y extensión identifican un archivo, no su integridad ni derechos de uso.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

**Antes de empezar:** XMB funcionando en [Adrenaline](20-psp-adrenaline.md) y una prueba PS1 con derechos de uso.

![Ruta → Icono → Partida](../assets/21-ps1-eboot.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Tener icono en la lista no garantiza que el archivo esté completo.

**¿Para qué?** Evitar borrar juegos funcionales por un fallo individual.

**¿Cómo?** Comprueba el árbol, después el arranque y al final la partida.

**¿Cuándo usarlo?** Si PS1 aparece como datos dañados o se congela en la primera pantalla.

## En la práctica

~~~text
ux0:pspemu/PSP/GAME/
└── NombreJuego/
    └── EBOOT.PBP
~~~

1. Comprueba el nombre del archivo y que no haya dos niveles de carpeta con el mismo nombre. Muestra las extensiones en Windows para detectar un nombre como `EBOOT.PBP.pbp`. Si el archivo está incompleto, extrae el candidato del conjunto de pruebas sin borrar los que funcionan.
2. Abre el juego en el XMB, espera a que pase de la portada y realiza una acción de juego. Si puedes, guarda y vuelve a cargar. Un icono, una miniatura o un menú no sustituyen esa comprobación.
3. Registra por separado: **datos dañados**, **abre y se queda en la primera pantalla** o **jugable en la prueba**. Si falla un archivo y funciona otro con el mismo entorno, revisa el archivo y su compatibilidad antes de tocar Adrenaline.

**Observado:** Kelvin conservó cuatro títulos PS1 probados y retiró los que aparecían dañados o se quedaban en la primera pantalla. No se verificó la causa de cada fallo ni se incluyen métodos de obtención de juegos.

[← Capítulo 20](20-psp-adrenaline.md) · [Capítulo 22 →](22-paquetes-licencias.md)

**Referencia oficial:** [Guía del usuario de Sony](https://manuals.playstation.net/document/en/psvita/game/game_ps1.html) para el sistema original. No certifica configuraciones de terceros ni autoriza contenido comercial.

## Comprueba tu autonomía

**Datos para las actividades:** Nombres hipotéticos PruebaA.PBP, Nota.txt y Ficha.bin; fichas sucesivas icono visible, pantalla inicial visible y acción de muestra propia registrada. Ningún contenido comercial.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica nombre y extensión de tres fichas hipotéticas. | Tres fichas con nombre y extensión separados; no deduce integridad ni licencia del formato. |
| Intermedia · transfiere | Distingue icono visible, pantalla inicial y acción confirmada. | Tres niveles de evidencia ordenados, indicando qué observación respalda cada registro. |
| Difícil · decide | Diseña registro de archivo propio que no abre, comparando observaciones sin convertir o descargar archivos. | Ficha de diagnóstico que separa archivo propio, síntoma y comparación; no realiza conversión ni descarga. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-21) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-21).

**Recuperación activa:**

- **24 horas:** Una ficha PBP muestra icono pero no pantalla. Qué estado se puede afirmar y qué dato falta?
- **7 días:** Aplica y combina. Maqueta de tres archivos: prueba-a.PBP con icono visible, prueba-b.PBP con pantalla inicial y control no probado, nota.txt sin interfaz. Separa nombre/extensión de observación de funcionamiento; indica qué fichas aún no acreditan ejecución completa.
- **30 días:** Diagnostica y transfiere. Un inventario considera dos PBP compatibles porque comparten extensión y recomienda borrar una ficha que solo muestra icono. Corrige la regla de evaluación: diseña una tabla nombre/extensión, icono, pantalla, acción y autorización; explica por qué ni extensión ni icono garantizan integridad.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-21). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](22-paquetes-licencias.md).
