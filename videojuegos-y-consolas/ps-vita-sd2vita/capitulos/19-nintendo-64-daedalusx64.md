# 19 · Nintendo 64 con DaedalusX64: diagnostica el compilador gráfico

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **dependencias y muestra autorizada** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Un compilador gráfico es componente de renderización; contar archivos no mide jugabilidad.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

**Antes de empezar:** Consola preparada, administrador de archivos y una muestra N64 autorizada. Lee el [capítulo 18](18-vita-db-y-dependencias.md) si falta una dependencia.

![Dependencia → Arranque → Compatibilidad](../assets/19-nintendo-64-daedalusx64.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Que un juego aparezca en la lista no demuestra que se pueda ejecutar.

**¿Para qué?** Separar un error de la aplicación de la compatibilidad de cada título.

**¿Cómo?** Primero abre DaedalusX64 sin juegos; luego clasifica una prueba por título.

**¿Cuándo usarlo?** Cuando añadas Nintendo 64 o veas un error de libshacccg.

## En la práctica

1. Usa la documentación de [DaedalusX64-vitaGL](https://github.com/Rinnegatamante/DaedalusX64-vitaGL) para emparejar el VPK de tu versión con sus datos. En el caso práctico se usó `ux0:data/DaedalusX64/Roms/`. Formatos comunes: `.z64`, `.n64` y `.v64`. Respeta las carpetas indicadas para tu versión.
2. Si sale `Runtime shader compiler (libshacccg.suprx) is not installed.`, resuelve primero la dependencia indicada por el autor. En el caso se comprobó el entorno con VitaDB Downloader, PSM Runtime y ShaRKF00D; `ur0:data/libshacccg.suprx` identifica la biblioteca del compilador, no una ROM. No sustituyas manualmente archivos de sistema con una copia descargada al azar. No añadas plugins al tanteo.
3. Abre el emulador, carga un archivo, prueba controles y sonido y usa la opción de salir o volver a la lista de tu versión. Si el emulador abre pero ese juego va lento, vuelve a los ajustes por defecto y cambia solo una opción **por juego**. No confundas una imagen de portada con evidencia de compatibilidad.
4. Anota **detectado / arranca / jugable en la prueba**. El caso reportó 68 archivos detectados y un arranque jugable de *Super Mario 64*, con buen rendimiento observado por Kelvin, sin medición de FPS. No se probaron 68 juegos.

**Tu comprobación:** confirma que el mensaje de dependencia desapareció y que un juego responde a los controles; son dos resultados diferentes.

[← Capítulo 18](18-vita-db-y-dependencias.md) · [Capítulo 20 →](20-psp-adrenaline.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Maqueta: DaedalusX64 menú abre, 20 entradas detectadas, una muestra propia funciona en una acción breve; otro mensaje «dependencia no disponible», versión sin anotar.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Distingue aplicación que abre, archivo detectado y muestra comprobada. | Tres estados diferenciados y la evidencia que respalda cada uno; no generaliza jugabilidad. |
| Intermedia · transfiere | Haz ficha de mensaje de dependencia, sin descargar o instalar componentes. | Ficha con mensaje, versión y referencia oficial a revisar; no ejecuta ni descarga dependencia. |
| Difícil · decide | Con 20 entradas detectadas y una prueba funcional, redacta un resultado limitado y otra prueba pendiente. | Informe que separa 20 entradas contadas, una muestra probada y comprobaciones que continúan pendientes. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-19) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-19).

**Recuperación activa:**

- **24 horas:** Una lista de 12 entradas y dos pruebas breves: redacta un resultado limitado con número de pendientes.
- **7 días:** Aplica y combina. Registro ficticio: 15 entradas detectadas, tres muestras propias abren, una de esas tiene controles comprobados, guardado no registrado. Identifica los recuentos de cada nivel y redacta dos cifras que no deben confundirse.
- **30 días:** Diagnostica y transfiere. Una reseña dice «compatibilidad 100 %» porque el menú lista 15 títulos y tres abren; otra ficha indica aviso de dependencia sin versión. Corrige la métrica, separa pendiente de pruebas e hipótesis del aviso. Redacta qué evidencia documental pedirías sin modificar nada.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-19). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](20-psp-adrenaline.md).
