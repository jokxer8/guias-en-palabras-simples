# 14 · RetroArch: abre un núcleo, prueba y guarda

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **aplicación autorizada y conservación** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Núcleo es motor de emulación; contenido es dato que abre; estado guardado no equivale al guardado propio de la app.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

RetroArch ofrece el menú; el **núcleo** es la pieza que reproduce el funcionamiento de una plataforma. Abrir el menú no es lo mismo que abrir el contenido. Y guardar con el menú de un juego no es lo mismo que congelar un instante con un **estado guardado** del emulador. Vas a comparar las dos acciones con una sola muestra propia o de distribución autorizada.

**Antes de empezar:** Una Vita ya preparada, almacenamiento validado y un archivo de prueba de distribución autorizada.

![App → Núcleo → Prueba](../assets/14-retroarch-primera-prueba.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** La aplicación y el núcleo cumplen funciones diferentes.

**¿Para qué?** Saber si falla RetroArch, el motor de emulación, el archivo o los controles.

**¿Cómo?** Instala la aplicación y sus datos, y prueba una sola plataforma.

**¿Cuándo usarlo?** Antes de escanear una biblioteca completa o cambiar opciones avanzadas.

## En la práctica

1. En una consola ya preparada, instala el VPK de RetroArch siguiendo el [proyecto Libretro](https://docs.libretro.com/guides/install-psv/). Si la versión incluye un paquete de datos adicional, copia su contenido según la estructura indicada, con los recursos de RetroArch bajo `ux0:data/retroarch/`. Evita crear accidentalmente `retroarch/retroarch/`.
2. Abre RetroArch. **Load Core** elige el motor de una plataforma; **Load Content** abre tu archivo de prueba. Si el núcleo no aparece, revisa la distribución y versión de Vita antes de copiar complementos de otro equipo.
3. Prueba dirección, dos botones y audio. En controles, cambia solo un ajuste cada vez. En nuestro equipo el atajo de menú fue **L + R + START + SELECT**; comprueba tu combinación en **Settings → Input → Hotkeys**, porque puede variar.
4. Haz un guardado **dentro del juego** y comprueba que reaparece al cerrar y volver a abrir. Prueba aparte un **estado guardado**, que congela el instante del emulador y depende más de la versión del núcleo. Cierra el contenido antes de extraer la tarjeta o apagar.

**Qué debe verse:** primero el nombre del núcleo y luego una imagen que responde a los botones. Si un título abre con pantalla negra, comprueba otro archivo autorizado y conocido de esa misma plataforma antes de cambiar de núcleo. [Documentación de RetroArch](https://docs.libretro.com/).

### Práctica de lectura

Ves el menú de RetroArch y una partida guardada dentro del juego. Tras volver a abrirlo, esa partida carga, pero un estado instantáneo no. ¿Qué funciona realmente y qué falta revisar? No cuentes como perdido el progreso del juego si hay evidencia separada de que se conserva.

[← Capítulo 13](13-apps-y-carpetas.md) · [Capítulo 15 →](15-nes-y-super-nintendo.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Fichas: interfaz de RetroArch visible, núcleo de prueba identificado, muestra propia A sin prueba; registro B menú visible; C muestra abierta, guardada y reabierta según maqueta.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Dibuja interfaz, núcleo y muestra autorizada. | Esquema de tres capas (interfaz, núcleo y contenido) con flecha entre ellas. |
| Intermedia · transfiere | Diseña ficha para controles y audio, dejando ejecución pendiente si no hay muestra. | Ficha de controles y audio con estado observado o no probado, e identifica muestra autorizada. |
| Difícil · decide | Compara dos registros ficticios, uno de menú visible y otro de guardado probado. | Dos registros diferenciados por nivel de prueba y justificación de qué evidencia faltaría para acreditar persistencia. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-14) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-14).

**Recuperación activa:**

- **24 horas:** Ficha menú visible y audio sin probar: escribe qué se confirmó y cuál comprobación falta.
- **7 días:** Aplica y combina. Ficha de prueba A: menú visible, núcleo declarado, muestra propia no abre. B: menú visible, muestra propia abre y controles responden, guardado no comprobado. C: muestra propia abre pero audio sin probar. Clasifica interfaz, motor, carga, interacción y persistencia por ficha.
- **30 días:** Diagnostica y transfiere. Una reseña mezcla esos tres resultados y declara «el núcleo funciona en todas las muestras y guarda». Elabora una tabla que impida generalizar esa frase: escribe qué fase está acreditada por cada ficha y qué falta observar en un entorno autorizado; no abras contenido ni ejecutes software.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-14). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](15-nes-y-super-nintendo.md).
