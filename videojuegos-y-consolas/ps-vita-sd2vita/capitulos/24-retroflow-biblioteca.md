# 24 · RetroFlow: organiza la biblioteca y las portadas

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **motor y catálogo** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Biblioteca lista referencias; portada es representación; lanzar requiere que la aplicación maneje el dato.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Un catálogo puede mostrar un libro aunque todavía no lo hayas abierto. Con RetroFlow, **detectar** significa encontrarse con una entrada; **mostrar arte** es añadirle una imagen; **lanzar** es intentar abrirla con su aplicación. Esas tres señales se comprueban por separado.

**Antes de empezar:** Comprueba antes un juego por plataforma directamente en su emulador.

![Carpeta → Categoría → Abrir](../assets/24-retroflow-biblioteca.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Mostrar una portada, detectar un archivo y jugar son cosas distintas.

**¿Para qué?** Usar un lanzador como índice visual sin cambiar las rutas al azar.

**¿Cómo?** Asigna una carpeta por categoría, rescanea y abre una muestra desde la biblioteca.

**¿Cuándo usarlo?** Después de configurar emuladores o mover una carpeta real.

## En la práctica

1. Instala y abre [RetroFlow Launcher](https://github.com/jimbob4000/RetroFlow-Launcher). En las opciones de escaneo, identifica la categoría y cambia **solo** su directorio cuando no coincide con tus carpetas. Los nombres de los menús pueden variar; busca **Scan Settings**, **Edit Game Directories** y **Rescan**.
2. Vuelve a escanear. Comprueba primero una entrada de Mega Drive, PSP o PS1. RetroFlow organiza y lanza: para RetroArch, Adrenaline o DaedalusX64 debes verificar que la aplicación correspondiente se encuentra instalada y acepta ese archivo.
3. Si no sale una portada o un fondo, comprueba conexión, nombre y coincidencia en la base de imágenes. Las portadas son opcionales; si el juego abre, no muevas su carpeta para arreglar una portada.
4. Cuando las categorías detecten lo esperado, oculta las que no uses y marca favoritos. Si hay duplicados, revisa si dos categorías leen la misma ruta.

**Mapa de carpetas del proyecto** (simplificado: `vpk` y `roms` son organización propia, no estructura interna completa):

~~~text
ux0:
├── data/retroarch/
├── data/DaedalusX64/Roms/
├── data/RetroFlow/
├── roms/{nes,snes,gb,gbc,gba,genesis,neogeo}/
├── pspemu/ISO/
├── pspemu/PSP/GAME/NombreJuego/EBOOT.PBP
└── vpk/{01-Base,02-Emuladores,03-Opcionales,04-Dependencias}/
~~~

**Resultado reportado:** biblioteca con categorías y arte, e integración PSP/PS1. **Tu comprobación:** abre una muestra desde RetroFlow y vuelve al menú. Si falta el arte pero abre, regístralo como un problema visual.

### Práctica de lectura

Una muestra autorizada abre desde su emulador y se ve en el catálogo, pero no tiene portada. Clasifica el resultado como fallo de lectura, ausencia de arte o falta de prueba. ¿Qué carpeta mantendrías sin mover y por qué?

[← Capítulo 23](23-neo-geo-finalburn-neo.md) · [Capítulo 25 →](25-imagen-y-respaldo-nas.md)

## Comprueba tu autonomía

**Datos para las actividades:** Fichas: entrada A ausente, B visible sin portada; catálogo C y D apuntan /muestra/uno; E apunta /muestra/dos. No archivos reales.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Distingue una entrada ausente y otra sin portada. | Dos síntomas de biblioteca clasificados por referencia y representación visual. |
| Intermedia · transfiere | Compara catálogos ficticios con una ruta compartida y otra distinta. | Dos catálogos ficticios comparados por rutas; no asume identidad de archivos por nombre o portada. |
| Difícil · decide | Diseña un inventario que permita comprobar duplicados sin borrar ni mover archivos. | Inventario de referencias con criterio de revisión y conservación de todos los archivos. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-24) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-24).

**Recuperación activa:**

- **24 horas:** Dos portadas iguales apuntan a rutas diferentes. Explica qué puede inferirse de la imagen y qué requiere cotejo.
- **7 días:** resuelve [el caso de recuperación del módulo 03](../EVALUACIONES-ACUMULATIVAS.md#recuperación-03) cuando hayas terminado el tramo (si aún no, repite primero la actividad de 24 horas).
- **30 días:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-03) cuando tengas sus requisitos; antes de terminar el tramo, conserva el repaso de 24 horas. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 03. Intenta [la evaluación acumulativa del módulo 03](../EVALUACIONES-ACUMULATIVAS.md#módulo-03) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-03) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](25-imagen-y-respaldo-nas.md).
