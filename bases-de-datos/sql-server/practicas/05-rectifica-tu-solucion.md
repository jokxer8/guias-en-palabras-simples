# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-esquemas-claves-y-numeracion.md) · [Volver a las pistas](./05-pistas.md)

`SELECT comprobante, COUNT(*) AS usos FROM dbo.OrdenGuia05 GROUP BY comprobante HAVING COUNT(*) > 1;` → cero filas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** IDENTITY para clave interna, comprobante int NOT NULL UNIQUE, detalle nvarchar.
- **Intermedia:** SEQUENCE AS int START WITH 2000 INCREMENT BY 1 y NEXT VALUE FOR; revisión esperada 2000,2001.
- **Difícil:** Comprueba GROUP BY comprobante HAVING COUNT(*)>1 vacío; rechazo duplicado en ensayo separado y rollback; no presupone reutilización de valores.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
