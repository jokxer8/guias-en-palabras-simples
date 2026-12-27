# 26 · Verificación final, matriz de errores y glosario

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **conservación, pruebas y límites** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Una matriz agrupa evidencias; publicación histórica no certifica todos los equipos.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Imagina una foto de una biblioteca llena: prueba que se ven portadas, pero no que puedes abrir lo que aparece allí. Una **bitácora** es una nota que deja juntos el síntoma, la única comprobación realizada y su resultado. Vas a usarla para separar hechos observados de pruebas pendientes, sin convertir una captura en una garantía.

**Antes de empezar:** Ten a mano el modelo, el plan de almacenamiento y una muestra autorizada por plataforma. No hace falta que tengas todos los sistemas de la guía.

![Síntoma → Una comprobación → Evidencia](../assets/26-verifica-y-manten.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Un diagnóstico claro evita repetir un formato o una instalación que ya funcionaba.

**¿Para qué?** Mantener una bitácora que separe lo observado de lo pendiente.

**¿Cómo?** Anota el síntoma, cambia una sola variable y verifica el resultado.

**¿Cuándo usarlo?** Al cerrar la configuración y cada vez que agregues una plataforma o cambies de microSD.

## En la práctica

| Problema | Causa posible | Diagnóstico / próxima acción | Riesgo |
|---|---|---|---|
| Disk Imager no abre | Conflicto con unidad virtual | [Cierra Drive y vuelve a abrir, sin escribir](06-google-drive-y-win32-disk-imager.md). | Bajo |
| Error 21 durante Read | Lector inestable o error de lectura | [Aísla el lector y descarta la imagen parcial](25-imagen-y-respaldo-nas.md). | No usar el respaldo parcial |
| MicroSD no aparece o Windows pide formato | Montaje o sistema de archivos no reconocido | Cancela y [confirma YAMT/TexFAT frente a StorageMgr/exFAT](05-prepara-microsd-en-windows.md). MBR y GPT son esquemas de particiones, no sistemas de archivos. | Formatear borra el medio |
| Faltan VitaDeploy/VitaShell; VPK no aparece | Otro montaje, tarjeta vacía o carpeta incorrecta | [Arranca con la original y verifica ux0 y archivo](13-apps-y-carpetas.md). | No reinstalar a ciegas |
| RetroArch abre sin recursos o sin núcleos | Datos mal ubicados o versión incorrecta | [Comprueba que no anidaste el directorio](14-retroarch-primera-prueba.md). | No borrar configuraciones |
| DaedalusX64 pide libshacccg | Dependencia gráfica ausente | [Verifica versión y dependencia](19-nintendo-64-daedalusx64.md). | No sustituir archivos del sistema al azar |
| Adrenaline solicita 661.PBP; PSP/PS1 muestra daño | Sistema PSP no inicializado o archivo/ruta inválido | [Comprueba XMB](20-psp-adrenaline.md) antes de [revisar EBOOT](21-ps1-eboot.md). | Evita borrar juegos funcionales |
| PKGj vacío | Catálogo sin cargar o red | [Separa red y derechos de uso](22-paquetes-licencias.md). | No añade permisos |
| RetroFlow no detecta juegos o falta arte | Directorio o coincidencia de nombre | [Prueba el emulador directamente y revisa una categoría](24-retroflow-biblioteca.md). | Evita duplicar o mover todo |
| FBNeo reconoce el título pero faltan archivos | ROMset, conjunto principal o BIOS incompatibles | [Compara con DAT de esa versión](23-neo-geo-finalburn-neo.md). | No reconstruir el original |
| Juego abre y va lento | Compatibilidad por título o ajustes | Vuelve a valores conocidos; prueba una opción a la vez y registra el efecto. | No convertir una muestra en garantía |

**Lista final:** arranque; versión y estado anotados; capacidad y montaje; VitaDeploy/VitaShell si se usan; una prueba RetroArch por núcleo; menú PSP y una prueba PSP/PS1 si corresponde; DaedalusX64 y VitaDB si se usan; biblioteca, arte y favoritos; una partida guardada que vuelve a abrir; imagen, SHA-256 y restauración en medio aparte cuando se hagan. Marca cada fila como **observada**, **solo documentada**, **no aplicable** o **pendiente**, con fecha.

**Glosario abreviado:** firmware = software del dispositivo; VPK = instalador; `ux0:` = almacenamiento principal montado; `uma0:` = montaje secundario cuando se asigna; `ur0:` = almacenamiento interno del sistema, distinto de `imc0:` cuando se usa como volumen interno de usuario; núcleo = motor de una plataforma; estado = copia instantánea del emulador; BIOS = datos base de una máquina; DAT = lista de elementos esperados; SHA-256 = huella de un archivo para comparar copias. [FAQ de almacenamiento](11-preguntas-frecuentes.md).

**Cierre:** anota un éxito y un pendiente con evidencia. Una captura de portada muestra que RetroFlow detectó un título; para afirmar que lo ejecutó necesitas una prueba distinta. La copia maestra y su restauración se mantienen como pendientes del caso.

### Práctica de lectura

Registra este caso ficticio: la herramienta abrió, la copia se interrumpió y la tarjeta original sigue intacta. Anota un hecho verificado, una comprobación pendiente y la decisión de no usar el respaldo incompleto. No hace falta repetir la operación para resolver el ejercicio.

[← Capítulo 25](25-imagen-y-respaldo-nas.md) · [Volver al índice →](../README.md)

**Referencia oficial:** [Guía del usuario de Sony](https://manuals.playstation.net/document/en/psvita/cm/livearea.html) para el sistema original. No certifica configuraciones de terceros ni autoriza contenido comercial.

## Comprueba tu autonomía

**Datos para las actividades:** Ficha A detectada, B menú abierto, C muestra propia comprobada en acción; plataforma P tres detectadas/una acción, Q dos detectadas/ninguna acción. Respaldo documental coincidente, restauración pendiente.

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica resultados detectado, abierto y comprobado en una ficha. | Tres niveles de prueba ordenados en una ficha, cada uno con evidencia propia o falta de ella. |
| Intermedia · transfiere | Compara dos plataformas ficticias y marca las pendientes por separado. | Dos plataformas comparadas, identificando de forma independiente el alcance y las comprobaciones pendientes. |
| Difícil · decide | Crea un plan de revisión mensual con inventario, respaldo y criterios de detener cambios. | Plan mensual con inventario, copia, límites de prueba y criterio de parada, sin intervenir en el dispositivo. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-26) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-26).

**Recuperación activa:**

- **24 horas:** En revisión siguiente el conteo aumenta de 5 a 6 sin nuevo respaldo. Redacta qué evidencia falta y condición de parada.
- **7 días:** resuelve [el caso de recuperación del módulo 04](../EVALUACIONES-ACUMULATIVAS.md#recuperación-04) cuando hayas terminado el tramo (si aún no, repite primero la actividad de 24 horas).
- **30 días:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-04) cuando tengas sus requisitos; antes de terminar el tramo, conserva el repaso de 24 horas. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 04. Intenta [la evaluación acumulativa del módulo 04](../EVALUACIONES-ACUMULATIVAS.md#módulo-04) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-04) si falta evidencia. No bloquea tu acceso a otros capítulos. [Volver al índice](README.md).
