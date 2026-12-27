# 13 · Prepara las carpetas e instala un VPK propio

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **montaje validado y respaldo** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Un VPK es paquete de aplicación; origen y licencia importan, y una carpeta no convierte el contenido en autorizado.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

**Antes de empezar:** Consola ya preparada, montaje comprobado, administrador de archivos disponible y una copia fuera de la tarjeta. Si faltan iconos, lee antes el [diagnóstico](10-solucion-de-problemas.md).

![Carpeta → Instalador → Aplicación](../assets/13-apps-y-carpetas.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Tener un instalador copiado no significa que exista una aplicación instalada.

**¿Para qué?** Reducir extracciones de la microSD y saber qué archivo corresponde a cada herramienta.

**¿Cómo?** Organiza los instaladores por función e instala uno a la vez mediante el gestor disponible.

**¿Cuándo usarlo?** Cuando ya confirmaste qué dispositivo está montado en ux0:.

## En la práctica

1. Antes de sacar la microSD, apaga por completo. Si Windows no puede leer el volumen, cancela el formato y usa solo una [ruta de transferencia compatible](08-transferencia-ftp.md). Un cable de carga no garantiza transferencia; el lector solo sirve con un volumen que Windows puede leer.
2. Separa instaladores VPK, paquetes de datos y tus archivos de práctica. Guarda nombre, versión, autor y origen de cada aplicación. No borres la original para «hacer espacio» en este punto.
3. En la Vita preparada, abre **VitaShell** o un administrador de archivos que ya funcione. Comprueba `ux0:` y navega a tu carpeta `vpk`. Selecciona e instala solo el VPK de una herramienta de confianza y vuelve a LiveArea para abrirla. Si una aplicación solicita permisos elevados y no entiendes por qué, cancela.
4. Si VitaShell o VitaDeploy no aparecen al cambiar la tarjeta, antes de instalar nada vuelve a la original con la consola apagada. Si reaparecen, has aislado un problema de contenido o montaje de la nueva. Si no dispones de ningún gestor funcional, no borres ni reinstales el sistema como primera reacción.

~~~text
ux0:vpk/
├── 01-Base/
├── 02-Emuladores/
├── 03-Opcionales/
└── 04-Dependencias/
~~~

**Ejemplo:** poner un VPK legítimo en `01-Base` y verificar que primero se ve como archivo y, después de instalarlo, como una aplicación diferente en LiveArea. En la experiencia del proyecto se volvió a disponer de VitaDeploy y VitaShell; ese resultado no justifica repetir una modificación de firmware cada vez que falte una burbuja.

**Comprueba:** abre solo la aplicación recién instalada. Si no aparece, revisa la ruta y el mensaje de instalación antes de mover otros archivos. Fuentes: [VitaShell](https://github.com/TheOfficialFloW/VitaShell), [VitaDeploy](https://github.com/SKGleba/VitaDeploy).

[← Capítulo 12](12-antes-de-cambiar-la-consola.md) · [Capítulo 14 →](14-retroarch-primera-prueba.md)

## Comprueba tu autonomía

**Datos para las actividades:** Fichas inventadas «Utilidad A» autor Equipo A v1.2 licencia libre declarada; «Utilidad B» v2 sin autor ni licencia; paquete, notas propias y muestra propia en lista.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Diseña inventario ficticio con paquete, versión y licencia. | Inventario con cuatro campos: paquete, autor, versión y licencia, usando nombres inventados. |
| Intermedia · transfiere | Clasifica instalador, datos y material de prueba en carpetas de ejemplo. | Tres clases de material separadas por carpeta y propósito; no incluye descarga ni ejecución. |
| Difícil · decide | Evalúa una ficha de un VPK sin origen conocido y decide qué no instalar. | Ficha que evalúa procedencia y licencia, declara incertidumbre y justifica decisión de instalación o aplazamiento sin ejecutarla. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-13) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-13).

**Recuperación activa:**

- **24 horas:** Ficha «Editor C», licencia no anotada y autor declarado: qué requisito aún falta antes de considerar su uso?
- **7 días:** Aplica y combina. Inventario ficticio: archivo Analizador.vpk con autor y licencia registrados, notas propias en notas.txt y Utilidad.vpk de fuente desconocida; no hay aplicación visible en la ficha. Clasifica instalador, datos y estado de procedencia; separa qué demuestra el nombre de archivo de qué demuestra la licencia.
- **30 días:** Diagnostica y transfiere. Un inventario afirma «VPK copiado = aplicación instalada y autorizada». La ficha solo registra nombre, versión y carpeta; autor/licencia ausentes e interfaz no observada. Corrige la afirmación en tres columnas (paquete, instalación, autorización), añade qué datos pedirías y deja estado pendiente sin ejecutar nada.

[Contrasta ambos casos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#repasos-13). Estos intervalos parten de esta lección; no requieren terminar el módulo ni acceder a medios reales.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Recorrido documental; mantén sin intervenir los medios reales. [Siguiente lectura →](14-retroarch-primera-prueba.md).
