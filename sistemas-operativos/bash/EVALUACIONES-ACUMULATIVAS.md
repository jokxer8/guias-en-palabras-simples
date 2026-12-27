# Evaluaciones acumulativas · Bash

[Volver a la guía](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rúbricas generales](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)

Cada evaluación combina varios capítulos ya estudiados en un escenario nuevo. Solo Bash en una carpeta desechable y con datos inventados. No uses privilegios administrativos ni sobrescribas archivos. Si no puedes ejecutar, trabaja como lectura y anota esa limitación.

Antes de leer la solución, entrega una ficha con predicción, consulta o procedimiento, resultado observado, justificación, condición de parada y grado de ayuda. Registra qué conocimientos combinaste. No hay calificación automática: compárala después con la rectificación.

**Evaluación acumulativa:** aplica escala común de 100 puntos y umbral inicial orientativo de 80, siempre con requisitos esenciales de seguridad y conservación. La comprensión, planificación, funcionamiento o solución documental razonada, errores, organización, pruebas y justificación se valoran por separado según la [rúbrica general](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). El nivel de ayuda (0–4) se registra aparte y no es una nota porcentual. Una limitación técnica pendiente no demuestra ejecución.

## Módulo 01

**Primeras órdenes (01–02)**

**Situación:** Un tablero necesita las etiquetas «Sala Este», «abierto» y «Turno de tarde». Cada etiqueta debe ocupar exactamente una línea y mostrar sus propios límites.

1. **Comprende y anticipa.** Antes de ejecutar, dibuja qué argumentos recibiría `printf` si pasas las frases sin comillas.
2. **Investiga y combina.** Construye una orden que muestre las tres etiquetas, sin guardar archivos. Predice el número de líneas y después coteja.
3. **Decide y comprueba.** Cambia solo la segunda etiqueta a «en revisión» y conserva tres argumentos. Explica por qué no cambia el número de líneas.

**Criterios de aceptación:** Tres etiquetas completas por separado; predicción previa; cambio de solo una; no usa archivos.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-01)

**Recorrido recomendado:** [Capítulo 01](capitulos/01-que-es-bash.md) · [Capítulo 02](capitulos/02-argumentos-y-comillas.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/03-guarda-un-valor-en-una-variable.md).

**Prueba que evita aprobar una omisión:** Enviar las frases sin comillas: debe producir más líneas que la versión correcta.

### Recuperación 01

**7 días.** Tablero: «Zona A», «en espera», «Turno 3»; después cambia segunda por «cerrado». Predice y verifica tres líneas antes/después.

### Transferencia 01

**30 días.** Cartel: «Archivo central» y «Turno  nuevo» (dos espacios). Se requieren dos etiquetas y sus delimitadores. Compara una orden con comillas y otra sin ellas.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-01). [Regresar al cierre de módulo](capitulos/02-argumentos-y-comillas.md).

## Módulo 02

**Datos y tuberías (03–04)**

**Situación:** Una lista ficticia tiene `listo: cable`, `pendiente: red`, `nota: antes estaba pendiente: audio` y `pendiente: pantalla`. Quieres mostrar título reutilizable y contar solo líneas que comienzan por pendiente.

1. **Comprende y anticipa.** Define una variable de título y predice qué forma de comillas expandirá su valor.
2. **Investiga y combina.** Construye una tubería que seleccione únicamente las pendientes y otra que cuente las líneas recibidas.
3. **Decide y comprueba.** Cambia solo el estado de pantalla a listo y vuelve a predecir y comparar el conteo; explica por qué no se incluye la nota.

**Criterios de aceptación:** Título se expande conservando espacios; conteos coinciden con líneas seleccionadas antes y después; justifica si la coincidencia interna se incluye; no escribe archivos.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-02)

**Recorrido recomendado:** [Capítulo 03](capitulos/03-guarda-un-valor-en-una-variable.md) · [Capítulo 04](capitulos/04-conecta-comandos-con-tuberias.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/05-lee-el-codigo-de-salida.md).

**Prueba que evita aprobar una omisión:** Usar grep pendiente sin ^ incluye la nota; debe fallar al cotejar filas y conteos.

### Recuperación 02

**7 días.** Título «Turno de noche» y filas «pendiente: acta», «hecho: llamada», «nota: pendiente: cita»; escribe el título expandido y conteo.

### Transferencia 02

**30 días.** Tablero «Inventario semanal»: pendientes A y B, nota contiene pendiente: C internamente; cambia B a hecho. Conserva título con espacios y comprueba selección y total.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-02). [Regresar al cierre de módulo](capitulos/04-conecta-comandos-con-tuberias.md).

## Módulo 03

**Decisiones y estado (05–06)**

**Situación:** Un guion recibe una etiqueta de inventario ficticia. Si hay texto válido según la regla simple del capítulo, imprime «Registrada:» y la etiqueta. Si falta texto, deja aviso por salida de errores y estado distinto de cero.

1. **Comprende y anticipa.** Dibuja dos caminos y predice estado y canal de salida para argumento vacío y «Caja Norte».
2. **Investiga y combina.** Escribe el guion usando solo símbolos ya enseñados; ejecútalo con datos ficticios y registra el estado inmediatamente.
3. **Decide y comprueba.** Agrega un caso sin argumentos y otro con etiqueta de dos espacios interiores. Explica qué caso demuestra que el silencio no basta para saber el resultado.

**Criterios de aceptación:** Preserva espacios, valida ausencia, éxito y fallo diferenciados, captura estado antes de otra orden; no escribe ficheros salvo el propio guion de prueba.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-03)

**Recorrido recomendado:** [Capítulo 05](capitulos/05-lee-el-codigo-de-salida.md) · [Capítulo 06](capitulos/06-escribe-tu-primer-guion-con-una-decision.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Siguiente módulo →](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md).

**Prueba que evita aprobar una omisión:** Omitir la condición o imprimir aviso en stdout: el caso vacío y la medición separada de canales detectan ambas omisiones.

### Recuperación 03

**7 días.** Invoca guion de etiqueta con «Caja  A» (dos espacios) y cadena vacía; registra canal y código.

### Transferencia 03

**30 días.** Registro de aula con etiqueta «Biblioteca Norte», llamada sin argumento y cadena vacía explícita; diseña prueba que detecte si el comando imprime error en stdout en vez de stderr.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-03). [Regresar al cierre de módulo](capitulos/06-escribe-tu-primer-guion-con-una-decision.md).

## Módulo 04

**Automatizar y comprobar (07–13)**

**Situación:** Una persona te pasa, en un directorio temporal, tres fichas inventadas dentro de la carpeta nueva `fichas`, llamadas `turno norte.txt`, `turno sur.txt` y `turno vacío.txt`. Los dos primeros tienen dos y tres líneas completas; el último está vacío. Además existe una carpeta con extensión `.txt` que no debes tratar como fichero.

1. **Comprende y anticipa.** Diseña una función para distinguir archivo regular y un bucle que preserve nombres; predice informe para los tres archivos.
2. **Investiga y combina.** Genera informe ordenado con conteo y nombre sin escribir sobre las fichas; separa los avisos y define qué sucede con la carpeta inválida.
3. **Decide y comprueba.** Repite caso válido, crea caso con ruta ausente y compara las entradas. Presenta ejecución, código y contenido, o lectura si no tienes Bash; no sobrescribas archivos existentes.

**Criterios de aceptación:** Número de filas y conteos coinciden con los archivos regulares de entrada; nombres intactos; tratamiento de carpeta justificado; repetición y conservación comprobadas; fallo documentado; sin acceso privilegiado.

**Entregable:** ficha del escenario, tres respuestas razonadas y limitaciones de evidencia. Si necesitas ayuda, registra primero la duda concreta.

[Rectifica después de resolver](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-04)

**Recorrido recomendado:** [Capítulo 07](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md) · [Capítulo 13](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md) · [rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Resuelve sin consultar rectificación; registra pistas y nivel de autonomía. Si falta un criterio, vuelve a los capítulos de este tramo y usa la recuperación como segunda oportunidad. [Volver al índice](capitulos/README.md).

**Prueba que evita aprobar una omisión:** Sin comillas rompe nombres; ordenar sin criterio fijo puede variar; -e incluye directorios; omitir carpeta ausente puede producir éxito vacío; todos se distinguen mediante filas/estados y comparación.

### Recuperación 04

**7 días.** Fichas «a b.txt» 2 líneas, «c.txt» 0, directorio «d.txt». Predice informe y rechazo de directorio.

### Transferencia 04

**30 días.** Tres fichas regulares «taller norte.txt» 1 línea, «taller sur.txt» 4, «vacía.txt» 0 y directorio «falso.txt». Repite informe con carpeta válida y luego desde carpeta de prueba sin fichas.

[Contrasta los dos casos después de intentar](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#módulo-04). [Regresar al cierre de módulo](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md).
