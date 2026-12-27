# Evaluaciones acumulativas · Linux

[Volver a la guía](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rúbricas generales](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)

Cada evaluación combina varios capítulos ya estudiados en un escenario nuevo. Los módulos 01 y 02 se resuelven completamente en papel; los siguientes también pueden hacerse como lectura documental. Las ejecuciones requieren una máquina virtual desechable autorizada, con datos ficticios. Las fichas no requieren instalar, modificar el equipo real ni consultar infraestructura del autor. Cuando falte un requisito, marca lectura o pendiente. En el último caso operativo, el instructor prepara la causa sin revelarla.

Antes de leer la solución, entrega una ficha con predicción, consulta o procedimiento, resultado observado, justificación, condición de parada y grado de ayuda. Registra qué conocimientos combinaste. No hay calificación automática: compárala después con la rectificación.

**Evaluación acumulativa:** aplica escala común de 100 puntos y umbral inicial orientativo de 80, siempre con requisitos esenciales de seguridad y conservación. La comprensión, planificación, funcionamiento o solución documental razonada, errores, organización, pruebas y justificación se valoran por separado según la [rúbrica general](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). El nivel de ayuda (0–4) se registra aparte y no es una nota porcentual. Una limitación técnica pendiente no demuestra ejecución.

## Módulo 01

**Entender y elegir (01–02)**

**Situación:** Una biblioteca comunitaria tiene un equipo x86-64, 4 GB de RAM y 30 GB libres. Necesita escribir documentos en español, videollamadas y una impresora cuyo controlador aún no se conoce.

1. **Comprende y anticipa.** Dibuja núcleo, distribución, escritorio y aplicación en un esquema; traza el camino de una solicitud de impresión.
2. **Investiga y combina.** Compara dos distribuciones de escritorio consultando sus requisitos oficiales. Anota las dos comprobaciones que faltan sobre videollamadas e impresora.
3. **Decide y comprueba.** Recomienda una prueba inicial sin instalar. Si un requisito no se confirma, explica el límite y cuál sería la alternativa.

**Criterios de aceptación:** Distingue cuatro capas; compara RAM y espacio por separado; no afirma compatibilidad sin prueba; la recomendación preserva el sistema habitual.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-01)

**Recorrido recomendado:** [Capítulo 01](capitulos/01-que-es-linux.md) · [Capítulo 02](capitulos/02-elige-y-prueba-linux.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/03-descarga-y-verifica-la-iso.md).

**Prueba que evita aprobar una omisión:** Aceptar por espacio sin mirar RAM falla con A; confundir capas falla al pedir explicación de la impresora.

### Recuperación 01

**7 días.** Un equipo x86-64 ficticio de 2 GB RAM y 40 GB libres requiere notas. Edición A requiere 3 GB/20, B 1 GB/20. Distingue capas, elige provisionalmente y documenta compatibilidad pendiente.

### Transferencia 01

**30 días.** Aula: 8 GB RAM y 10 GB libres, archivo de notas, impresora sin datos. Edición 4 GB/20. Identifica capa de interfaz, limitación y decisión de prueba segura.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-01). [Regresar al cierre de módulo](capitulos/02-elige-y-prueba-linux.md).

## Módulo 02

**Preparar una VM segura (03–04)**

**Situación:** Un archivo de instalación x86-64 se descargó junto con una lista de huellas. Ficha ficticia: firma de la lista confirmada, huella de la descarga distinta, disco virtual nuevo de 32 GB y una nota que se quiere conservar tras instalación.

1. **Comprende y anticipa.** Distingue qué valida la firma y qué valida la huella; anota si la descarga cumple las condiciones.
2. **Investiga y combina.** Dibuja la ISO y el destino virtual, identifica qué elemento puede retirarse al reiniciar y qué disco no debe conectarse.
3. **Decide y comprueba.** Prepara una lista de aceptación de dos etapas: antes de instalar y después de reiniciar, incluyendo el archivo de prueba. No instales nada en este caso.

**Criterios de aceptación:** Decisión compatible con las dos comprobaciones; distingue destino virtual del equipo físico; persistencia separada de arranque.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-02)

**Recorrido recomendado:** [Capítulo 03](capitulos/03-descarga-y-verifica-la-iso.md) · [Capítulo 04](capitulos/04-instala-linux-en-una-maquina-virtual.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/05-identifica-un-dispositivo.md).

**Prueba que evita aprobar una omisión:** Aceptar firma sola o arranque solo falla en los dos expedientes.

### Recuperación 02

**7 días.** Firma de lista válida y hash distinto, disco virtual 20 GB. Decide si arrancar y qué disco preservas.

### Transferencia 02

**30 días.** ISO ficticia firmada y huella igual; VM arranca desde disco nuevo 30 GB, pero nota no aparece después de reinicio. Separa las tres evidencias.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-02). [Regresar al cierre de módulo](capitulos/04-instala-linux-en-una-maquina-virtual.md).

## Módulo 03

**Reconocer entorno y archivos (05–06)**

**Situación:** Una persona ve Ethernet en Ubuntu invitado, pero su portátil conectado por Wi-Fi tiene un fallo de impresora. En el explorador ve `lista.txt` en Documentos; su terminal aparece en la carpeta personal y no muestra el archivo. La actualización ofrece paquetes y una nueva versión del sistema.

1. **Comprende y anticipa.** Separa anfitrión, invitado y periférico físico en tres observaciones.
2. **Investiga y combina.** Diseña el contraste de rutas para localizar el archivo sin crear, mover ni borrar.
3. **Decide y comprueba.** Clasifica los avisos de paquetes frente a cambio completo de versión; redacta qué pospones y qué evidencia necesitas para estudiar la impresora.

**Criterios de aceptación:** No da por probado hardware físico; localiza mediante ruta y nombre; conserva archivos; distingue actualizaciones de migración.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-03)

**Recorrido recomendado:** [Capítulo 05](capitulos/05-identifica-un-dispositivo.md) · [Capítulo 06](capitulos/06-archivos-y-actualizaciones.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/07-permisos-de-un-archivo.md).

**Prueba que evita aprobar una omisión:** Tratar nombre como identidad o enumeración como función deja sin explicación ambas fichas.

### Recuperación 03

**7 días.** Anfitrión Wi-Fi, VM Ethernet, pwd dice /home/alumno y nota está en Documentos. Qué dos consultas permiten localizarla sin tocar datos?

### Transferencia 03

**30 días.** VM enumera adaptador; archivo lista.txt existe también en Descargas; actualización ofrece paquete y versión de sistema. Distingue dos rutas y tres evidencias.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-03). [Regresar al cierre de módulo](capitulos/06-archivos-y-actualizaciones.md).

## Módulo 04

**Observar antes de cambiar (07–10)**

**Situación:** En una VM de aula, una cuenta lectora no logra editar `entrega.txt`; un servicio muestra activo y una advertencia de hace una hora. La simulación de instalación de una utilidad propone retirar otro paquete.

1. **Comprende y anticipa.** Identifica qué comprobaciones corresponden a permiso, proceso/unidad y registro. Anota hipótesis que cada una resolvería.
2. **Investiga y combina.** Compara la hora de advertencia con el estado actual y formula una comprobación de funcionalidad, sin cambiar servicios.
3. **Decide y comprueba.** Decide si aprobar la instalación simulada y documenta una alternativa de solo lectura. Entrega matriz de síntoma, hipótesis, prueba y límite.

**Criterios de aceptación:** No usa sudo ni permisos generales para el archivo; no confunde estado con funcionamiento; detecta retiro ajeno y se detiene.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-04)

**Recorrido recomendado:** [Capítulo 07](capitulos/07-permisos-de-un-archivo.md) · [Capítulo 10](capitulos/10-instala-y-retira-un-paquete.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/11-comprueba-espacio-y-recupera-una-copia.md).

**Prueba que evita aprobar una omisión:** Aprobar cambios por status o por aviso antiguo falla; ignorar retirada ajena incumple seguridad.

### Recuperación 04

**7 días.** Archivo modo r-- para lector, servicio activo y aviso de ayer, simulación retira paquete ajeno. Decide qué leer y qué no aprobar.

### Transferencia 04

**30 días.** Carpeta niega paso, archivo permite lectura; servicio inactivo tras finalizar tarea breve con registro de éxito. Simulación propone dependencias sin retiros. Discute qué datos faltan antes de probar.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-04). [Regresar al cierre de módulo](capitulos/10-instala-y-retira-un-paquete.md).

## Módulo 05

**Almacenamiento y red (11–12)**

**Situación:** Una VM muestra 12 GB libres y una carpeta de prácticas de 2 GB. Una copia restaurada tiene el mismo nombre pero huella distinta. El adaptador virtual tiene IPv4 y no se muestra ruta por defecto.

1. **Comprende y anticipa.** Explica qué miden `df` y `du`, y predice si el nombre igual basta para aceptar el archivo.
2. **Investiga y combina.** Dibuja original, copia, directorio vacío de recuperación y comparación; indica cuál no se toca.
3. **Decide y comprueba.** Redacta una ficha de red (interfaz, dirección y ruta) y otra de restauración; propone siguiente comprobación sin alterar DNS ni red.

**Criterios de aceptación:** Separa espacio libre de ocupado; reconoce restauración no confirmada; red incompleta no prueba falta de Internet; no modifica orígenes.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-05)

**Recorrido recomendado:** [Capítulo 11](capitulos/11-comprueba-espacio-y-recupera-una-copia.md) · [Capítulo 12](capitulos/12-entiende-la-red-de-tu-maquina-virtual.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/13-gestiona-usuarios-y-permisos-compartidos.md).

**Prueba que evita aprobar una omisión:** Confundir espacio libre con ocupado o igualdad de nombre con contenido falla en estos datos.

### Recuperación 05

**7 días.** Ficha df 8 GB libres, carpeta 6 GB, copia de nombre igual/bytes distintos, red IPv4 sin ruta. Describe límites.

### Transferencia 05

**30 días.** Destino ficticio 3 GB libres, copia prevista 5 GB, restaurado no observado y default via anotada. Define decisión y pruebas separadas.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-05). [Regresar al cierre de módulo](capitulos/12-entiende-la-red-de-tu-maquina-virtual.md).

## Módulo 06

**Operar y recuperar (13–16)**

**Situación:** En una VM ficticia, una cuenta necesita leer el acta del club sin editarla. La tarea programada aparece registrada, pero el destino de copia está vacío; un respaldo anterior permanece disponible.

1. **Comprende y anticipa.** Completa una matriz de acceso esperado para propietario, lector y terceros; define cómo comprobarlo sin privilegios generales.
2. **Investiga y combina.** Distingue estado de la unidad, programación, diario y fichero producido. Propón dos hipótesis para el destino vacío.
3. **Decide y comprueba.** Prepara un plan de recuperación en un directorio nuevo, comparando con referencia y anotando incidentes. No borres ni reemplaces el original.

**Criterios de aceptación:** Pruebas por rol; confirma ejecución con diario y dato producido; recuperación aislada y comparación; conserva referencia.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-06)

**Recorrido recomendado:** [Capítulo 13](capitulos/13-gestiona-usuarios-y-permisos-compartidos.md) · [Capítulo 16](capitulos/16-opera-y-recupera-tu-laboratorio.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/17-aisla-la-causa-de-un-servicio-local.md).

**Prueba que evita aprobar una omisión:** Aprobar solo por copia o por matriz parcial falla ante restaurado discrepante y acceso excesivo.

### Recuperación 06

**7 días.** Lector debe leer sin escribir; observa lectura sí y escritura sí. Temporizador visible sin archivo ni diario. Registra dos fallos de criterios.

### Transferencia 06

**30 días.** Gestor y lector con accesos esperados, diario 11:00 copia exitosa pero restaurado tiene contenido distinto; presenta matriz y pruebas faltantes.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-06). [Regresar al cierre de módulo](capitulos/16-opera-y-recupera-tu-laboratorio.md).

## Módulo 07

**Diagnóstico independiente (17–21)**

**Situación:** Un laboratorio local presenta una página incorrecta tras una actualización. El servicio aparece activo y el usuario informa que antes se leía otra página. Un instructor puede preparar una VM de prueba sin decir la causa; si estudias solo, utiliza las observaciones ficticias del enunciado y registra que no fue diagnóstico operativo.

1. **Comprende y anticipa.** Anota síntoma y dos hipótesis que no sean equivalentes; predice qué observarías si cada una fuera cierta.
2. **Investiga y combina.** Diseña consultas de estado, diario, escucha y respuesta; explica cómo distinguir las evidencias y conservar una referencia.
3. **Decide y comprueba.** Propón decisión de cambio mínimo solo tras identificar causa, prueba posterior y nuevo arranque. Documenta un límite y aplica la rúbrica independiente del capítulo 21 si un instructor prepara el caso.

**Criterios de aceptación:** Las hipótesis preceden a las pruebas; no se anticipa causa; se verifica contenido y persistencia, no solo estado; ninguna acción en producción.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-07)

**Recorrido recomendado:** [Capítulo 17](capitulos/17-aisla-la-causa-de-un-servicio-local.md) · [Capítulo 21](capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Volver al índice](capitulos/README.md).

**Prueba que evita aprobar una omisión:** Cambiar puerto al azar o acreditar persistencia con mismo ID viola el alcance y no pasa.

### Recuperación 07

**7 días.** Servicio activo, escucha prevista y respuesta «Cartel B» cuando se esperaba «Cartel A». Formula dos hipótesis sin editar.

### Transferencia 07

**30 días.** Expediente: unidad inactiva; diario «carpeta de trabajo inexistente»; escucha ausente; después de ajuste documentado responde contenido esperado pero ID de arranque no cambia. Defiende diagnóstico y límites.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-07). [Regresar al cierre de módulo](capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md).
