# Evaluaciones acumulativas · Linux

[Volver a la guía](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rúbricas generales](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)

Cada evaluación combina varios capítulos ya estudiados en un escenario nuevo. Solo en una máquina virtual desechable autorizada, con datos ficticios. Las fichas no requieren instalar, modificar el equipo real ni consultar infraestructura del autor. Cuando falte un requisito, marca lectura o pendiente. En el último caso operativo, el instructor prepara la causa sin revelarla.

Antes de leer la solución, entrega una ficha con predicción, consulta o procedimiento, resultado observado, justificación, condición de parada y grado de ayuda. Registra qué conocimientos combinaste. No hay calificación automática: compárala después con la rectificación.

## Módulo 01

**Entender y elegir (01–02)**

**Situación:** Una biblioteca comunitaria tiene un equipo x86-64, 4 GB de RAM y 30 GB libres. Necesita escribir documentos en español, videollamadas y una impresora cuyo controlador aún no se conoce.

1. **Comprende y anticipa.** Dibuja núcleo, distribución, escritorio y aplicación en un esquema; traza el camino de una solicitud de impresión.
2. **Investiga y combina.** Compara dos distribuciones de escritorio consultando sus requisitos oficiales. Anota las dos comprobaciones que faltan sobre videollamadas e impresora.
3. **Decide y comprueba.** Recomienda una prueba inicial sin instalar. Si un requisito no se confirma, explica el límite y cuál sería la alternativa.

**Criterios de aceptación:** Distingue cuatro capas; compara RAM y espacio por separado; no afirma compatibilidad sin prueba; la recomendación preserva el sistema habitual.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-01)

## Módulo 02

**Preparar una VM segura (03–04)**

**Situación:** Un archivo de instalación x86-64 se descargó junto con una lista de huellas. Ficha ficticia: firma de la lista confirmada, huella de la descarga distinta, disco virtual nuevo de 32 GB y una nota que se quiere conservar tras instalación.

1. **Comprende y anticipa.** Distingue qué valida la firma y qué valida la huella; anota si la descarga cumple las condiciones.
2. **Investiga y combina.** Dibuja la ISO y el destino virtual, identifica qué elemento puede retirarse al reiniciar y qué disco no debe conectarse.
3. **Decide y comprueba.** Prepara una lista de aceptación de dos etapas: antes de instalar y después de reiniciar, incluyendo el archivo de prueba. No instales nada en este caso.

**Criterios de aceptación:** Decisión compatible con las dos comprobaciones; distingue destino virtual del equipo físico; persistencia separada de arranque.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-02)

## Módulo 03

**Reconocer entorno y archivos (05–06)**

**Situación:** Una persona ve Ethernet en Ubuntu invitado, pero su portátil conectado por Wi-Fi tiene un fallo de impresora. En el explorador ve `lista.txt` en Documentos; su terminal aparece en la carpeta personal y no muestra el archivo. La actualización ofrece paquetes y una nueva versión del sistema.

1. **Comprende y anticipa.** Separa anfitrión, invitado y periférico físico en tres observaciones.
2. **Investiga y combina.** Diseña el contraste de rutas para localizar el archivo sin crear, mover ni borrar.
3. **Decide y comprueba.** Clasifica los avisos de paquetes frente a cambio completo de versión; redacta qué pospones y qué evidencia necesitas para estudiar la impresora.

**Criterios de aceptación:** No da por probado hardware físico; localiza mediante ruta y nombre; conserva archivos; distingue actualizaciones de migración.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-03)

## Módulo 04

**Observar antes de cambiar (07–10)**

**Situación:** En una VM de aula, una cuenta lectora no logra editar `entrega.txt`; un servicio muestra activo y una advertencia de hace una hora. La simulación de instalación de una utilidad propone retirar otro paquete.

1. **Comprende y anticipa.** Identifica qué comprobaciones corresponden a permiso, proceso/unidad y registro. Anota hipótesis que cada una resolvería.
2. **Investiga y combina.** Compara la hora de advertencia con el estado actual y formula una comprobación de funcionalidad, sin cambiar servicios.
3. **Decide y comprueba.** Decide si aprobar la instalación simulada y documenta una alternativa de solo lectura. Entrega matriz de síntoma, hipótesis, prueba y límite.

**Criterios de aceptación:** No usa sudo ni permisos generales para el archivo; no confunde estado con funcionamiento; detecta retiro ajeno y se detiene.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-04)

## Módulo 05

**Almacenamiento y red (11–12)**

**Situación:** Una VM muestra 12 GB libres y una carpeta de prácticas de 2 GB. Una copia restaurada tiene el mismo nombre pero huella distinta. El adaptador virtual tiene IPv4 y no se muestra ruta por defecto.

1. **Comprende y anticipa.** Explica qué miden `df` y `du`, y predice si el nombre igual basta para aceptar el archivo.
2. **Investiga y combina.** Dibuja original, copia, directorio vacío de recuperación y comparación; indica cuál no se toca.
3. **Decide y comprueba.** Redacta una ficha de red (interfaz, dirección y ruta) y otra de restauración; propone siguiente comprobación sin alterar DNS ni red.

**Criterios de aceptación:** Separa espacio libre de ocupado; reconoce restauración no confirmada; red incompleta no prueba falta de Internet; no modifica orígenes.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-05)

## Módulo 06

**Operar y recuperar (13–16)**

**Situación:** En una VM ficticia, una cuenta necesita leer el acta del club sin editarla. La tarea programada aparece registrada, pero el destino de copia está vacío; un respaldo anterior permanece disponible.

1. **Comprende y anticipa.** Completa una matriz de acceso esperado para propietario, lector y terceros; define cómo comprobarlo sin privilegios generales.
2. **Investiga y combina.** Distingue estado de la unidad, programación, diario y fichero producido. Propón dos hipótesis para el destino vacío.
3. **Decide y comprueba.** Prepara un plan de recuperación en un directorio nuevo, comparando con referencia y anotando incidentes. No borres ni reemplaces el original.

**Criterios de aceptación:** Pruebas por rol; confirma ejecución con diario y dato producido; recuperación aislada y comparación; conserva referencia.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-06)

## Módulo 07

**Diagnóstico independiente (17–21)**

**Situación:** Un laboratorio local presenta una página incorrecta tras una actualización. El servicio aparece activo y el usuario informa que antes se leía otra página. Un instructor puede preparar una VM de prueba sin decir la causa; si estudias solo, utiliza las observaciones ficticias del enunciado y registra que no fue diagnóstico operativo.

1. **Comprende y anticipa.** Anota síntoma y dos hipótesis que no sean equivalentes; predice qué observarías si cada una fuera cierta.
2. **Investiga y combina.** Diseña consultas de estado, diario, escucha y respuesta; explica cómo distinguir las evidencias y conservar una referencia.
3. **Decide y comprueba.** Propón decisión de cambio mínimo solo tras identificar causa, prueba posterior y nuevo arranque. Documenta un límite y aplica la rúbrica independiente del capítulo 21 si un instructor prepara el caso.

**Criterios de aceptación:** Las hipótesis preceden a las pruebas; no se anticipa causa; se verifica contenido y persistencia, no solo estado; ninguna acción en producción.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-07)
