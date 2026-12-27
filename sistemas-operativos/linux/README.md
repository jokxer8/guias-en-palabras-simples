# Linux de 0 a profesional

![En palabras simples · Linux de 0 a profesional](assets/portada-en-palabras-simples.svg)

[← Sistemas operativos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** Completa · 21 capítulos publicados.

Del escritorio a los servicios.

## Antes de empezar

No necesitas instalar nada para los primeros capítulos. Usa una máquina virtual o entorno aparte para las prácticas del sistema.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-que-es-linux.md). Si ya recorriste la guía, ve a la [práctica final](capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md).

## Tu ruta de aprendizaje

![Distingue sistema y escritorio → Lee permisos y registros → Restaura y verifica un servicio](assets/mapa-del-recorrido.svg)

1. Distingue sistema y escritorio.
2. Lee permisos y registros.
3. Restaura y verifica un servicio.

**Meta del recorrido:** Recuperar un servicio y comprobar en el laboratorio que volvió a responder.

## Una prueba para aterrizarlo

Una aplicación no abre. Antes de reinstalar, distingue si falta el proceso, si el servicio falló o si el archivo no es accesible. Guarda un dato que te permita descartar cada caso.

**Evidencia que puedes guardar al terminar:** Un servicio de laboratorio recuperado, con el registro del fallo y la comprobación posterior. Las prácticas de instalación no requieren cambiar el equipo principal.

¿Tu equipo va lento? ¿Te hablaron de Ubuntu o Debian y no sabes qué cambiaría para ti? Empieza por entender qué hace Linux y comprobar qué programas y dispositivos necesitas. Los primeros capítulos no requieren instalar nada ni escribir comandos.

## Capítulos disponibles

| Capítulo | Qué vas a hacer | Cómo sabrás que terminaste |
|---|---|---|
| [01 · ¿Qué es Linux y dónde lo usas?](capitulos/01-que-es-linux.md) | Distinguir núcleo, distribución y escritorio. Comparar Android, Debian, Ubuntu, AnduinOS y Kali. | Puedes explicar por qué compartir un núcleo no hace que dos sistemas ejecuten las mismas aplicaciones. |
| [02 · Elige y prueba Linux sin instalarlo](capitulos/02-elige-y-prueba-linux.md) | Revisar memoria, procesador, programas y periféricos. Si quieres, probar el escritorio desde un USB. | Puedes anotar qué funcionó, qué falló y qué quedó sin probar antes de decidir si continúas. |
| [03 · Descarga y verifica la ISO](capitulos/03-descarga-y-verifica-la-iso.md) | Elegir la imagen correcta y distinguir la firma de la huella SHA-256. | Puedes anotar la imagen exacta y el resultado de ambas comprobaciones. |
| [04 · Instala Linux en una máquina virtual](capitulos/04-instala-linux-en-una-maquina-virtual.md) | Instalar en un disco virtual nuevo, retirar la ISO e iniciar el sistema. | Ubuntu abre sin la ISO y puedes volver a abrir un archivo después de reiniciar. |
| [05 · Identifica un dispositivo que Linux no reconoce](capitulos/05-identifica-un-dispositivo.md) | Identificar qué hardware ve Linux sin instalar controladores. | El invitado muestra Ethernet virtual y el Wi-Fi físico queda sin probar. |
| [06 · Encuentra tus archivos y actualiza tus aplicaciones](capitulos/06-archivos-y-actualizaciones.md) | Ver un mismo archivo en Archivos y en la terminal; revisar actualizaciones ordinarias. | Encuentras prueba.txt y distingues actualizaciones normales de un cambio de versión. |
| [07 · Entiende los permisos de un archivo](capitulos/07-permisos-de-un-archivo.md) | Leer los permisos de una copia y cambiar un solo permiso. | Quita y devuelve solo la escritura del propietario. |
| [08 · Distingue un proceso de un servicio](capitulos/08-procesos-y-servicios.md) | Distinguir una instancia en ejecución de una unidad administrada. | Anota un PID y el estado de una unidad sin modificarla. |
| [09 · Lee los registros antes de diagnosticar](capitulos/09-lee-registros.md) | Relacionar una entrada del diario con su unidad y arranque. | Anotas hora, unidad y mensaje o indicas por qué no pudiste leerlo. |
| [10 · Instala y retira un paquete de práctica](capitulos/10-instala-y-retira-un-paquete.md) | Consultar el origen y probar una instalación reversible en la VM. | Distingues el estado del paquete, la versión candidata y tus propios archivos. |
| [11 · Comprueba espacio y recupera una copia](capitulos/11-comprueba-espacio-y-recupera-una-copia.md) | Distingue el espacio libre del tamaño de una carpeta y restaura sin reemplazar. | El original y el restaurado coinciden; el original permanece intacto. |
| [12 · Entiende la red de tu máquina virtual](capitulos/12-entiende-la-red-de-tu-maquina-virtual.md) | Identifica el adaptador, la dirección y la ruta sin tocar la conexión. | Registra interfaz, dirección y ruta, o qué dato no aparece. |
| [13 · Gestiona usuarios y permisos compartidos](capitulos/13-gestiona-usuarios-y-permisos-compartidos.md) | Controlar el acceso con un grupo de práctica. | Una cuenta de práctica tiene el acceso previsto a una carpeta de laboratorio, sin privilegios innecesarios. |
| [14 · Configura y comprueba un servicio de laboratorio](capitulos/14-configura-y-comprueba-un-servicio-de-laboratorio.md) | Comprobar una tarea local de systemd sin abrir puertos. | Verificas el estado y el registro de un servicio local y puedes revertir el cambio sin exponerlo. |
| [15 · Programa y verifica un respaldo pequeño](capitulos/15-programa-y-verifica-un-respaldo-pequeno.md) | Programar una sola copia en la VM sin permisos de administrador. | Distingues la ejecución programada de una restauración comprobada. |
| [16 · Proyecto integrador: opera y recupera tu laboratorio](capitulos/16-opera-y-recupera-tu-laboratorio.md) | Simular la ausencia de un archivo sin borrarlo. | Recuperas el archivo y comparas su contenido con una referencia. |
| [17 · Aísla la causa de un servicio local que no responde](capitulos/17-aisla-la-causa-de-un-servicio-local.md) | Distingue fallos de proceso, escucha y respuesta. | Sigue la comprobación del capítulo. |
| [18 · Documenta el incidente y comprueba la recuperación](capitulos/18-documenta-y-comprueba-la-recuperacion.md) | Registra la reparación y compruébala tras un nuevo arranque. | Sigue la comprobación del capítulo. |
| [19 · Prácticas fáciles: reconoce y revisa tu entorno](capitulos/19-practicas-faciles-reconoce-y-revisa-tu-entorno.md) | Reconoce la distribución, permisos, procesos, almacenamiento, red y registros. | Sigue la comprobación del capítulo. |
| [20 · Prácticas intermedias: prepara una carpeta compartida y recupera sus datos](capitulos/20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md) | Comprueba permisos, respaldo y recuperación en una carpeta de práctica. | Sigue la comprobación del capítulo. |
| [21 · Prácticas difíciles: recupera un servicio de laboratorio](capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md) | Recupera un servicio local y compara los archivos tras reiniciar. | Sigue la comprobación del capítulo. |

### De tus archivos al sistema

Encuentra `prueba.txt` en el 06, usa una copia para aprender permisos en el 07 y luego observa tu sesión y un servicio en el 08. Los ejercicios distinguen cuándo puedes cambiar algo y cuándo conviene solo mirar.

## Elige cómo empezar

- **Solo quieres entender qué es:** empieza por 01. No necesitas un equipo con Linux para hacer la práctica.
- **Quieres saber si te conviene:** pasa a 02 con las especificaciones de tu equipo y una lista de los programas y periféricos que no puedes sustituir.
- **Quieres probar en tu propio equipo:** hazlo solo con un USB tuyo cuyo contenido puedas borrar. La preparación borra ese USB. Verifica la ISO en el capítulo 03 antes de preparar el USB; luego vuelve al 02 y elige la opción de prueba sin abrir el instalador ni cambiar particiones.

## Qué viene después

| Etapa | Qué aprenderás | Estado |
|---|---|---|
| Instalación física | Considerarla solo después de una prueba de compatibilidad y con un respaldo verificado. Queda fuera de los capítulos 03 y 04. | Planificada |
| Resolver problemas de hardware | Identificar dispositivo y controlador; aplicar soluciones específicas queda para otra práctica. | Iniciada en 05 |
| Usar y mantener el sistema | Archivos y actualizaciones en 06; permisos en 07; procesos y servicios en 08, registros en 09, un paquete de práctica en 10, espacio en 11 y permisos compartidos en 13. | En curso |
| Administrar y recuperar | Observa la red de tu VM en 12, prueba un servicio local en 14 y practica el respaldo programado y la recuperación en 15–16. | En curso |

Las instrucciones de compatibilidad dependen del equipo y de la edición: un escritorio ligero puede ayudar, pero no sustituye comprobar tus aplicaciones, el Wi-Fi, el sonido y los periféricos. Si la prueba falla, anota el resultado antes de intentar instalar un controlador.

[Ver la secuencia y las comprobaciones de cada etapa](PLAN-MAESTRO.md)

**Para aprender comandos y automatización paso a paso:** sigue [Bash desde cero](../bash/README.md). Bash es un intérprete; no reemplaza la guía del sistema.

## Evaluaciones acumulativas

Al cerrar cada módulo, resuelve un caso nuevo que combina los capítulos anteriores. [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación separada](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md). No se agregan capítulos ni se altera el recorrido. Las evaluaciones no certifican dominio profesional ni ejecución real sin evidencia.


## Recorrido de evaluación · 3.1

Comienza por la entrada indicada en la guía. Cada cierre conduce a una evaluación acumulativa con datos concretos y una segunda oportunidad de recuperación. La práctica diaria usa autonomía 0–4, y el cierre usa la rúbrica de 100; el nivel de ayuda se registra aparte. Leer no acredita ejecución.

[Matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.md) · [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md)

- 01–02: [evaluación 01](EVALUACIONES-ACUMULATIVAS.md#módulo-01) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-01).
- 03–04: [evaluación 02](EVALUACIONES-ACUMULATIVAS.md#módulo-02) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-02).
- 05–06: [evaluación 03](EVALUACIONES-ACUMULATIVAS.md#módulo-03) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-03).
- 07–10: [evaluación 04](EVALUACIONES-ACUMULATIVAS.md#módulo-04) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-04).
- 11–12: [evaluación 05](EVALUACIONES-ACUMULATIVAS.md#módulo-05) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-05).
- 13–16: [evaluación 06](EVALUACIONES-ACUMULATIVAS.md#módulo-06) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-06).
- 17–21: [evaluación 07](EVALUACIONES-ACUMULATIVAS.md#módulo-07) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-07).
