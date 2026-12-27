# 25 · Respalda la microSD en imagen y verifica la copia en el NAS

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **copia y evidencia** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Una imagen de dispositivo es una lectura del medio; SHA-256 compara bytes; restauración es otra prueba. No hacer escritura en este ejercicio.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y modifica solo la ficha o el escenario ficticio de la práctica intermedia.

**Límite de la actividad:** Solo fichas ficticias de lectura o planificación; no intervengas en el equipo ni en los archivos reales. La actividad nueva es de lectura o planificación; no instala, formatea, restaura ni descarga contenido.

## Lo que vas a entender

Imagina dos respaldos: en uno copias carpetas que puedes abrir; en el otro guardas una **imagen**, un archivo que reproduce el medio leído por la herramienta. Para comparar la imagen antes y después de transferirla usas una **huella SHA-256** calculada con `Get-FileHash` en PowerShell. Si coincide, es evidencia de que las dos copias tienen el mismo contenido; comprobar si una tarjeta restaurada arranca es otra prueba.

**Antes de empezar:** Tarjeta funcional, lector estable, espacio local aproximadamente igual a la capacidad física, y destino privado en el NAS. No necesitas modificar la Vita.

![Leer → Calcular SHA-256 → Comparar](../assets/25-imagen-y-respaldo-nas.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Una copia de carpetas no es lo mismo que una imagen entera y un archivo parcial no es un respaldo.

**¿Para qué?** Conservar el estado completo de la tarjeta y comprobar que llegó intacto a un segundo equipo.

**¿Cómo?** Lee la tarjeta, compara SHA-256 y reserva la restauración para otra tarjeta.

**¿Cuándo usarlo?** Al terminar la configuración y antes de cambios importantes.

## En la práctica

> [!WARNING]
> En Win32 Disk Imager, **Read** va de la tarjeta al archivo; **Write** va del archivo a la tarjeta y sobrescribe el destino. Para hacer la copia usa exclusivamente **Read**. Si Windows pide formatear, cancela. Si la herramienta no ofrece una lectura inequívoca de la tarjeta física, no improvises.

1. Apaga de verdad, extrae la microSD y conecta solo esa tarjeta. Confirma la letra y capacidad en Administración de discos. Cierra aplicaciones que usen el lector. Elige un archivo nuevo como `C:\Respaldos\vita-maestra.img`, fuera de OneDrive; no uses la tarjeta como destino. Confirma espacio y un sistema de archivos que admita archivos de más de 4 GB.
2. Selecciona **Read** y espera el mensaje de éxito. Si ves «Error 21: el dispositivo no está listo», no uses la imagen incompleta. El caso reportó un fallo alrededor del 93 %, sin causa confirmada. Antes de reintentar revisa conexión, otro puerto o lector y espacio. Si hay desconexiones repetidas, conserva la tarjeta y evita insistir.
3. Compara el tamaño con el esperado para la lectura completa del dispositivo. Una lectura configurada para limitarse a particiones asignadas no equivale a imagen de toda la tarjeta. Luego calcula SHA-256 en PowerShell:

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'C:\Respaldos\vita-maestra.img'
~~~

4. Transfiere al NAS por tu canal privado. Vuelve a calcular el hash sobre la **copia recibida** (por ejemplo abriendo su ruta de red desde PowerShell) y compara ambos. Guarda tamaño, fecha, modelo de tarjeta y versión de herramientas. No publiques la imagen ni las partidas ni rutas internas.
5. Para validar recuperación, usa una **segunda tarjeta** con capacidad efectiva igual o mayor y confirma tres veces el dispositivo antes de restaurar una imagen verificada con **Write**. Retira cualquier otra unidad extraíble, deja la original a salvo y prueba arranque, capacidad y un guardado. Nunca restaures sobre la única tarjeta que funciona. No llames «restaurado» a un hash que coincide: ese hash solo prueba integridad de la copia.

**Fuera de la imagen:** documenta por separado versión, controlador, montajes y ajustes internos de `ur0:`; la imagen de la microSD no contiene todo el estado interno de la consola. En este proyecto la copia maestra de la tarjeta al NAS y su restauración **siguen pendientes**. Fuentes: [Win32 Disk Imager](https://sourceforge.net/p/win32diskimager/wiki/Home/), [Get-FileHash de Microsoft](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/get-filehash).

### Práctica de lectura

La imagen local y la del NAS tienen una huella igual. Todavía no has probado recuperar una tarjeta de repuesto. ¿Qué anotarías como verificado y qué dejarías pendiente? Si una de las huellas no coincide, no uses esa copia para restaurar.

[← Capítulo 24](24-retroflow-biblioteca.md) · [Capítulo 26 →](26-verifica-y-manten.md)

## Comprueba tu autonomía

Resuelve sobre las fichas ficticias descritas; no se requiere consola, cuenta, archivos comerciales ni acceso al hardware. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica una copia completa y otra interrumpida. | Dos copias clasificadas según finalización documentada, sin afirmar recuperación. |
| Intermedia · transfiere | Compara dos tamaños y huellas ficticias e indica qué no se puede afirmar. | Tabla de tamaños y huellas de ambas fichas, con alcance exacto de cada comparación. |
| Difícil · decide | Diseña una bitácora de recuperación que preserve la original y marque restauración pendiente. | Bitácora de comprobación de copia y recuperación como fases separadas, estado pendiente y original protegido. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-25) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-25).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre copia y evidencia sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.
