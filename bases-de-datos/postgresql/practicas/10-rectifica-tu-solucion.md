# 10 · Rectifica tu solución

[Capítulo](../capitulos/10-limita-un-rol-a-los-datos-que-necesita.md) · [Pistas](10-pistas.md)

`GRANT SELECT (actividad) ON TABLE agenda_guias_10 TO lector_guias_10;` permite leer la actividad en el rol simulado; una consulta de `telefono` se rechaza. Deshaz cada ejecución.

Compara primero con tu predicción y explica qué condición hizo cambiar, o no, el resultado.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** GRANT SELECT(titulo) ON TABLE ... TO rol; desde rol SELECT titulo permitido.
- **Intermedia:** GRANT SELECT(codigo) permite ambos; SELECT codigo,titulo debe pasar.
- **Difícil:** SELECT contacto denegado; transacción abortada requiere ROLLBACK, prueba separada. Verifica rol y tabla ausentes después como administrador; no concedas SELECT de tabla.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
