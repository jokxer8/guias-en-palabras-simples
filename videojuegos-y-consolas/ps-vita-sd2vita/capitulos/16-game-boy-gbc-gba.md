# 16 · Game Boy, Color y Advance sin mezclar núcleos

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **plataforma y núcleo** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

GB, GBC y GBA no son la misma plataforma; una dependencia de firmware no autoriza conseguir archivos de terceros.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Los nombres Game Boy, Game Boy Color y Game Boy Advance se parecen, pero no representan exactamente la misma máquina. El **núcleo** interpreta la plataforma; la **BIOS** contiene datos de inicio de una máquina y se distingue del archivo de juego. Vas a separar «elegí el núcleo correcto», «abrió» y «recuperó un guardado» como comprobaciones distintas.

**Antes de empezar:** RetroArch abierto y una prueba autorizada por plataforma que vas a configurar.

![Juego → Familia → Núcleo](../assets/16-game-boy-gbc-gba.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** La palabra Game Boy identifica una familia, no un único sistema.

**¿Para qué?** Elegir Gambatte o gpSP y distinguir datos del juego de la BIOS.

**¿Cómo?** Prueba GB y GBC por separado en Gambatte y GBA en gpSP.

**¿Cuándo usarlo?** Cuando quieras incorporar portátiles de Nintendo a la biblioteca.

## En la práctica

| Sistema | Núcleo | Ruta del caso | Extensión típica |
|---|---|---|---|
| Game Boy | [Gambatte](https://docs.libretro.com/library/gambatte/) | `ux0:roms/gb/` | `.gb` |
| Game Boy Color | Gambatte | `ux0:roms/gbc/` | `.gbc` |
| Game Boy Advance | [gpSP](https://docs.libretro.com/library/gpsp/) | `ux0:roms/gba/` | `.gba` |

1. Carga Gambatte, abre primero un archivo GB; cierra y repite con GBC. Cada uno debe responder por separado. Mantén las carpetas separadas aunque el núcleo sea el mismo.
2. Selecciona gpSP para GBA. Si tu versión menciona BIOS, comprueba el apartado de firmware del núcleo y el mensaje que aparece localmente. El soporte de BIOS incorporada o externa depende de la compilación; si hace falta una externa, no copies archivos de origen dudoso.
3. Guarda dentro de cada juego de prueba y verifica al reabrir. Si solo falla GBA, revisa primero qué núcleo quedó seleccionado; no reinstales Gambatte ni RetroArch entero.

**Observado:** GB, GBC y GBA funcionaron en las pruebas reportadas. **Tu comprobación:** arranque, entrada y guardado por separado; la prueba de GB no cubre GBA.

### Práctica de lectura

Si GB y GBC abren con Gambatte, pero una muestra GBA sigue en la lista sin abrir, ¿qué comprobarías primero? Identifica la plataforma y el núcleo seleccionado antes de atribuir el fallo a todos los archivos o reemplazar RetroArch.

[← Capítulo 15](15-nes-y-super-nintendo.md) · [Capítulo 17 →](17-sega-mega-drive.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Fichas de muestras propias GB A abierta, GBC B sin prueba, GBA C mensaje de dependencia ausente; no se dispone de componente autorizado ni guardado comprobado.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Construye matriz de tres plataformas con columnas de prueba autorizada. | Matriz GB/GBC/GBA con columnas separadas para plataforma, muestra y estado de comprobación. |
| Intermedia · transfiere | Identifica qué falta cuando una plataforma presenta dependencia ausente. | Nota de dependencia ausente que identifica fuente de documentación y deja sin confirmar la solución. |
| Difícil · decide | Diseña verificación de guardado y recuperación por plataforma en papel, sin conseguir firmware. | Plan escrito con guardado y reapertura por plataforma, autorización requerida y ninguna descarga de firmware. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-16) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-16).

**Recuperación activa:**

- **24 horas:** GBC abre y guarda, GBA solo menú: qué estados y límites registras por separado?
- **7 días:** Aplica y combina. Tres fichas hipotéticas GB abre, GBC únicamente detectada, GBA mensaje de dependencia desconocida. Crea una tabla de plataforma, apertura, persistencia y dependencia; marca lo pendiente por separado y no deduzcas qué archivo se requiere.
- **30 días:** Diagnostica y transfiere. Un reporte dice «Como GB abre, también funciona GBA; basta conseguir la dependencia». Contrasta las fichas y corrige esa generalización: separa plataforma de motor, identifica la evidencia documental pendiente para GBA y conserva la autorización como requisito.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-16). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](17-sega-mega-drive.md).
