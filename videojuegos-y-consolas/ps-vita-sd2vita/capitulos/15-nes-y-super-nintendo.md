# 15 · NES y Super Nintendo: prueba una consola a la vez

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **núcleo y contenido** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Cada plataforma puede necesitar motor distinto; una extensión no transforma el contenido.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

NES y Super Nintendo pertenecen a la misma marca, pero son máquinas distintas. En RetroArch, el **núcleo** es el motor que interpreta el archivo para una de ellas. La **extensión**, como `.nes`, es el final del nombre y sirve como pista; renombrarla no convierte el contenido. Antes de probar, relaciona la plataforma de tu muestra autorizada con el motor previsto.

**Antes de empezar:** Completa la [primera prueba de RetroArch](14-retroarch-primera-prueba.md). Usa un archivo autorizado por plataforma.

![Plataforma → Núcleo → Tres pruebas](../assets/15-nes-y-super-nintendo.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Dos archivos de Nintendo no son necesariamente para la misma máquina.

**¿Para qué?** Asociar una extensión y una biblioteca a su núcleo sin adivinar.

**¿Cómo?** Carga FCEUmm o Snes9x 2005 y registra imagen, sonido y controles.

**¿Cuándo usarlo?** Al incorporar las primeras consolas clásicas.

## En la práctica

| Sistema | Núcleo del caso | Carpeta elegida | Ejemplo de extensión |
|---|---|---|---|
| NES | [FCEUmm](https://docs.libretro.com/library/fceumm/) | `ux0:roms/nes/` | `.nes` |
| Super Nintendo | [Snes9x 2005](https://docs.libretro.com/library/snes9x_2005/) | `ux0:roms/snes/` | `.sfc`, `.smc` |

1. Prueba primero NES: selecciona FCEUmm, abre un archivo de la carpeta NES y registra si ves imagen, oyes sonido y puedes avanzar desde el menú. Cierra el contenido.
2. Repite con Snes9x 2005 y un archivo de Super Nintendo. Los nombres de las carpetas los elegimos nosotros, no son requisitos del núcleo. No cambies una extensión para intentar convertir un juego.
3. Si el audio va entrecortado, vuelve a los valores predeterminados, desactiva un filtro que hayas activado y compara antes y después. No des por comprobado el resto del catálogo.

**Resultado reportado en la Vita del caso:** NES con imagen, sonido y controles; Super Nintendo funcional en la prueba. **Tu comprobación:** una fila separada por sistema y por archivo de prueba.

### Práctica de lectura

Una muestra autorizada de NES pasó imagen, sonido y controles. La de Super Nintendo todavía no se abrió. Escribe dos filas de registro: una con las tres comprobaciones y otra con «pendiente». Explica por qué los resultados de la primera no se pueden copiar a la segunda.

[← Capítulo 14](14-retroarch-primera-prueba.md) · [Capítulo 16 →](16-game-boy-gbc-gba.md)

**Referencia documental:** consulta los enlaces del fabricante o proyecto indicados arriba, según el equipo y la versión.

## Comprueba tu autonomía

**Datos para las actividades:** Dos tarjetas documentales: muestra propia etiquetada NES y otra SNES; catálogo de núcleos del capítulo. NES abre y audio entrecortado; menú SNES visible, muestra sin abrir. Ningún archivo comercial.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Relaciona dos plataformas de ejemplo con fichas de núcleo sin descargar nada. | Dos plataformas relacionadas con fichas de núcleo usando documentación citada, sin obtener archivos. |
| Intermedia · transfiere | Compara resultado con audio entrecortado y menú funcional, distinguiendo pruebas. | Distingue evidencia de arranque y audio en dos observaciones, sin generalizar funcionamiento. |
| Difícil · decide | Diseña registro por plataforma y criterio de decisión si falla una sola. | Registro por plataforma y versión, criterio para estudiar fallo aislado y ningún cambio de archivos. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-15) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-15).

**Recuperación activa:**

- **24 horas:** Muestra NES abre con audio normal; SNES abre pero controles sin probar. Distingue resultados de cada plataforma.
- **7 días:** Aplica y combina. Fichas inventadas: NES muestra propia abre y control responde, audio pendiente; SNES muestra propia abre, audio normal, controles pendientes. Construye una matriz de plataforma, núcleo declarado, apertura, audio y controles diferenciando campos no registrados.
- **30 días:** Diagnostica y transfiere. Un informe combina las dos pruebas y declara ambas plataformas completas porque una confirmó audio y la otra controles. Reescribe con criterios independientes por plataforma y explica por qué trasladar el resultado de una muestra a la otra no prueba funcionamiento universal.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-15). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](16-game-boy-gbc-gba.md).
