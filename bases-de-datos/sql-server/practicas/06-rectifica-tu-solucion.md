# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-combina-filas-y-resume-por-area.md) · [Pistas](./06-pistas.md)

Agrega `HAVING COUNT(t.id)=0` después de GROUP BY y antes de ORDER BY. Sale Archivo/0/Sin casos.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Soporte2,Operación1,Archivo0,Calidad1.
- **Intermedia:** CASE WHEN COUNT(t.id)=0 THEN N'Sin casos' ELSE N'Con casos' END; Archivo sin casos.
- **Difícil:** Total4, suma4; COUNT(*) en Archivo daría1 por fila izquierda sin pareja.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
