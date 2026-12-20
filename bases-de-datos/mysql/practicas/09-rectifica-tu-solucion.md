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
