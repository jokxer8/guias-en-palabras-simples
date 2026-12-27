# 14 · Rectifica tu solución

[← Capítulo](../capitulos/14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md) · [Pistas](14-pistas.md)

Después de preparar el caso de práctica como indica el capítulo, compara tus consultas con esta propuesta:

```sql
INSERT INTO pedidos VALUES (4,'2026-12-02 03:59:00',10.00),(5,'2026-12-02 04:00:00',15.00);
SELECT DATE(CONVERT_TZ(instante_utc,'+00:00','-04:00')) AS dia_local,COUNT(*) AS cantidad,SUM(total) AS importe
FROM pedidos GROUP BY dia_local ORDER BY dia_local;
SELECT DATE(CONVERT_TZ(instante_utc,'+00:00','+02:00')) AS dia_local,COUNT(*) AS cantidad,SUM(total) AS importe
FROM pedidos GROUP BY dia_local ORDER BY dia_local;
SELECT COUNT(*),SUM(total) FROM pedidos;
```

UTC−04: 30/11 1/25.00, 01/12 3/110.00, 02/12 1/15.00. UTC+02: 01/12 3/125.00, 02/12 2/25.00. Ambos suman cinco pedidos y 150.00. Los importes no cambian; cambia su agrupación temporal.

Explica el resultado con tus palabras y guarda la evidencia. Los resultados son esperados; no se certificó ejecución en servidor.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** 1 corresponde 2 dic 23:59; 2 y 3 al 3 dic 00:00 y 14:00.
- **Intermedia:** 2 dic 1/12; 3 dic 2/28; suma 40.
- **Difícil:** UTC+02 los tres son 3 dic con suma 40; misma tabla y montos.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
