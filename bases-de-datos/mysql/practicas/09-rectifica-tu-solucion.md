# 09 · Rectifica tu solución

Después de intentar la práctica, compara tu decisión y sus resultados.

~~~sql
PREPARE ver_detalle_09 FROM
  'SELECT id, COALESCE(JSON_UNQUOTE(JSON_EXTRACT(datos, ''$.banco'')), ''sin banco'') AS banco FROM detalles_taller_09 WHERE id = ?';
SET @ficha = 1;
EXECUTE ver_detalle_09 USING @ficha;
SET @ficha = 2;
EXECUTE ver_detalle_09 USING @ficha;
DEALLOCATE PREPARE ver_detalle_09;
~~~

**Comprueba:** Primera llamada: `1 | B-4`; segunda: `2 | sin banco`. La consulta no cambió: cambió el dato que le pasaste.

[Volver al capítulo](../capitulos/09-reutiliza-consultas-y-lee-json.md) · [Pistas](09-pistas.md)


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** CALL ver_banco_09(3) da C-2.
- **Intermedia:** Con SET @ficha=2 y EXECUTE da sin banco; con 3 da C-2.
- **Difícil:** Con 9 no hay fila; COALESCE no crea filas, solo sustituye NULL de 2. DEALLOCATE PREPARE ver_detalle_09.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
