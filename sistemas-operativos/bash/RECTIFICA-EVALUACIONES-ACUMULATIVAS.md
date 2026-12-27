# Rectificación de las evaluaciones acumulativas · Bash

[Volver a evaluaciones](EVALUACIONES-ACUMULATIVAS.md) · [Plan Maestro](PLAN-MAESTRO.md)

Lee solo después de intentar el módulo. Las orientaciones no establecen que alguien ejecutó la actividad. Una alternativa que satisface los criterios y preserva el alcance es igualmente válida.

## Módulo 01

**Primeras órdenes (01–02)**

**Orientación razonada:** `printf '[%s]\n' 'Sala Este' 'abierto' 'Turno de tarde'` es una opción. Tres argumentos producen tres líneas; las comillas conservan espacios. Cambiar una etiqueta por otra frase entre comillas mantiene un argumento.

**Cotejo:** Tres etiquetas completas por separado; predicción previa; cambio de solo una; no usa archivos.

**Rectificación y puntuación:** aplica los 100 puntos de la [rúbrica general](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento o solución razonada 25, errores y límites 15, organización 10, pruebas o contraste documental 10 y justificación 10. Umbral inicial 80 y requisitos esenciales de seguridad, conservación y funcionamiento (o decisión documental correcta) obligatorios. Registra ayuda por separado.

**Recuperación y transferencia · respuesta modelo:** Dos listas de tres líneas; sin comillas se rompe Zona A/en espera/Turno 3. Las etiquetas del cartel conservan dos espacios y se imprimen dos veces como argumentos completos (dos líneas); sin comillas son cuatro palabras. Si solo comparas casos sin espacios, no detectas el fallo.

**Control de omisión:** Enviar las frases sin comillas: debe producir más líneas que la versión correcta. Si no puedes demostrar el requisito, vuelve al enunciado y resuelve la variante sin consultar.

[Regresar a la evaluación](EVALUACIONES-ACUMULATIVAS.md#módulo-01) · [Reforzar en el cierre del tramo](capitulos/02-argumentos-y-comillas.md).

## Módulo 02

**Datos y tuberías (03–04)**

**Orientación razonada:** Con `titulo='Turno de tarde'` y `printf '%s\n' "$titulo"` expandes valor; `grep '^pendiente:'` filtra por inicio y `wc -l` cuenta saltos de línea. La nota tiene otro prefijo. Dos coincidencias antes, una después.

**Cotejo:** Título se expande conservando espacios; conteos coinciden con líneas seleccionadas antes y después; justifica si la coincidencia interna se incluye; no escribe archivos.

**Rectificación y puntuación:** aplica los 100 puntos de la [rúbrica general](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento o solución razonada 25, errores y límites 15, organización 10, pruebas o contraste documental 10 y justificación 10. Umbral inicial 80 y requisitos esenciales de seguridad, conservación y funcionamiento (o decisión documental correcta) obligatorios. Registra ayuda por separado.

**Recuperación y transferencia · respuesta modelo:** Primera lista solo acta, conteo 1; la nota no comienza por pendiente. En segunda, pasa de 2 a 1, título intacto; si usas grep sin ancla, incluirá la nota. Explica qué información representa cada salida.

**Control de omisión:** Usar grep pendiente sin ^ incluye la nota; debe fallar al cotejar filas y conteos. Si no puedes demostrar el requisito, vuelve al enunciado y resuelve la variante sin consultar.

[Regresar a la evaluación](EVALUACIONES-ACUMULATIVAS.md#módulo-02) · [Reforzar en el cierre del tramo](capitulos/04-conecta-comandos-con-tuberias.md).

## Módulo 03

**Decisiones y estado (05–06)**

**Orientación razonada:** `${1-}` recibe vacío si falta; `[[ -n "$nombre" ]]` decide; `printf 'Registrada: %s\n' "$nombre"` y `exit 0` en éxito; aviso `printf '%s\n' 'Falta etiqueta' >&2` y `exit 2` en error. Dos espacios interiores no se pierden con comillas.

**Cotejo:** Preserva espacios, valida ausencia, éxito y fallo diferenciados, captura estado antes de otra orden; no escribe ficheros salvo el propio guion de prueba.

**Rectificación y puntuación:** aplica los 100 puntos de la [rúbrica general](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento o solución razonada 25, errores y límites 15, organización 10, pruebas o contraste documental 10 y justificación 10. Umbral inicial 80 y requisitos esenciales de seguridad, conservación y funcionamiento (o decisión documental correcta) obligatorios. Registra ayuda por separado.

**Recuperación y transferencia · respuesta modelo:** Caja  A: exacta y estado 0; vacío: aviso stderr, estado 2 (según modelo). Biblioteca Norte: preserva espacio, success; sin datos y vacío deben rechazarse, stderr vacío solo en éxito. Un guion que imprime el aviso en stdout incumple aunque devuelva error.

**Control de omisión:** Omitir la condición o imprimir aviso en stdout: el caso vacío y la medición separada de canales detectan ambas omisiones. Si no puedes demostrar el requisito, vuelve al enunciado y resuelve la variante sin consultar.

[Regresar a la evaluación](EVALUACIONES-ACUMULATIVAS.md#módulo-03) · [Reforzar en el cierre del tramo](capitulos/06-escribe-tu-primer-guion-con-una-decision.md).

## Módulo 04

**Automatizar y comprobar (07–13)**

**Orientación razonada:** Usar arreglo citado y `[[ -f ... ]]` dentro de función evita dividir nombres o aceptar carpeta; `wc -l < "$ruta"` cuenta líneas completas. El criterio de orden debe quedar declarado y constante. Separar aviso por ruta inválida; comparar los informes válidos y las fuentes antes/después. El estado de fallo no prueba por sí mismo la conservación.

**Cotejo:** Número de filas y conteos coinciden con los archivos regulares de entrada; nombres intactos; tratamiento de carpeta justificado; repetición y conservación comprobadas; fallo documentado; sin acceso privilegiado.

**Rectificación y puntuación:** aplica los 100 puntos de la [rúbrica general](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento o solución razonada 25, errores y límites 15, organización 10, pruebas o contraste documental 10 y justificación 10. Umbral inicial 80 y requisitos esenciales de seguridad, conservación y funcionamiento (o decisión documental correcta) obligatorios. Registra ayuda por separado.

**Recuperación y transferencia · respuesta modelo:** Primer caso 2 filas, conteos 2 y 0, directorio no tratado como archivo. Segundo 3 filas 1/4/0, informes iguales y fuentes intactas, directorio excluido. Sin ruta: no informe válido, aviso y estado de error; no sobrescribir.

**Control de omisión:** Sin comillas rompe nombres; ordenar sin criterio fijo puede variar; -e incluye directorios; omitir carpeta ausente puede producir éxito vacío; todos se distinguen mediante filas/estados y comparación. Si no puedes demostrar el requisito, vuelve al enunciado y resuelve la variante sin consultar.

[Regresar a la evaluación](EVALUACIONES-ACUMULATIVAS.md#módulo-04) · [Reforzar en el cierre del tramo](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md).
