# Rectificación de las evaluaciones acumulativas · Bash

[Volver a evaluaciones](EVALUACIONES-ACUMULATIVAS.md) · [Plan Maestro](PLAN-MAESTRO.md)

Lee solo después de intentar el módulo. Las orientaciones no establecen que alguien ejecutó la actividad. Una alternativa que satisface los criterios y preserva el alcance es igualmente válida.

## Módulo 01

**Primeras órdenes (01–02)**

**Orientación razonada:** `printf '[%s]\n' 'Sala Este' 'abierto' 'Turno de tarde'` es una opción. Tres argumentos producen tres líneas; las comillas conservan espacios. Cambiar una etiqueta por otra frase entre comillas mantiene un argumento.

**Cotejo:** Tres etiquetas completas por separado; predicción previa; cambio de solo una; no usa archivos.

**Rectificación y puntuación:** 25 puntos por analizar la situación inicial (conceptos y predicción), 30 por combinar los conocimientos y contrastar evidencia, 30 por decidir y justificar con un caso límite, 15 por documentar los resultados y su alcance. La seguridad es requisito indispensable: si se incumple, detén la actividad y revisa el requisito antes de continuar.

Anota el grado de ayuda y repite con otros datos a las 24 h; en una semana, combina con un módulo previo y en un mes, intenta un escenario diferente sin consultar esta hoja.

## Módulo 02

**Datos y tuberías (03–04)**

**Orientación razonada:** Con `titulo='Turno de tarde'` y `printf '%s\n' "$titulo"` expandes valor; `grep '^pendiente:'` filtra por inicio y `wc -l` cuenta saltos de línea. La nota tiene otro prefijo. Dos coincidencias antes, una después.

**Cotejo:** Título se expande conservando espacios; conteos coinciden con líneas seleccionadas antes y después; justifica si la coincidencia interna se incluye; no escribe archivos.

**Rectificación y puntuación:** 25 puntos por analizar la situación inicial (conceptos y predicción), 30 por combinar los conocimientos y contrastar evidencia, 30 por decidir y justificar con un caso límite, 15 por documentar los resultados y su alcance. La seguridad es requisito indispensable: si se incumple, detén la actividad y revisa el requisito antes de continuar.

Anota el grado de ayuda y repite con otros datos a las 24 h; en una semana, combina con un módulo previo y en un mes, intenta un escenario diferente sin consultar esta hoja.

## Módulo 03

**Decisiones y estado (05–06)**

**Orientación razonada:** `${1-}` recibe vacío si falta; `[[ -n "$nombre" ]]` decide; `printf 'Registrada: %s\n' "$nombre"` y `exit 0` en éxito; aviso `printf '%s\n' 'Falta etiqueta' >&2` y `exit 2` en error. Dos espacios interiores no se pierden con comillas.

**Cotejo:** Preserva espacios, valida ausencia, éxito y fallo diferenciados, captura estado antes de otra orden; no escribe ficheros salvo el propio guion de prueba.

**Rectificación y puntuación:** 25 puntos por analizar la situación inicial (conceptos y predicción), 30 por combinar los conocimientos y contrastar evidencia, 30 por decidir y justificar con un caso límite, 15 por documentar los resultados y su alcance. La seguridad es requisito indispensable: si se incumple, detén la actividad y revisa el requisito antes de continuar.

Anota el grado de ayuda y repite con otros datos a las 24 h; en una semana, combina con un módulo previo y en un mes, intenta un escenario diferente sin consultar esta hoja.

## Módulo 04

**Automatizar y comprobar (07–13)**

**Orientación razonada:** Usar arreglo citado y `[[ -f ... ]]` dentro de función evita dividir nombres o aceptar carpeta; `wc -l < "$ruta"` cuenta líneas completas. El criterio de orden debe quedar declarado y constante. Separar aviso por ruta inválida; comparar los informes válidos y las fuentes antes/después. El estado de fallo no prueba por sí mismo la conservación.

**Cotejo:** Número de filas y conteos coinciden con los archivos regulares de entrada; nombres intactos; tratamiento de carpeta justificado; repetición y conservación comprobadas; fallo documentado; sin acceso privilegiado.

**Rectificación y puntuación:** 25 puntos por analizar la situación inicial (conceptos y predicción), 30 por combinar los conocimientos y contrastar evidencia, 30 por decidir y justificar con un caso límite, 15 por documentar los resultados y su alcance. La seguridad es requisito indispensable: si se incumple, detén la actividad y revisa el requisito antes de continuar.

Anota el grado de ayuda y repite con otros datos a las 24 h; en una semana, combina con un módulo previo y en un mes, intenta un escenario diferente sin consultar esta hoja.
