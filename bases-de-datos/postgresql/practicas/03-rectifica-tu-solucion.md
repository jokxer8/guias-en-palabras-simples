# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-tiempo-zonas-e-intervalos.md)

```sql
SELECT (TIMESTAMPTZ '2026-12-17 09:00:00-04:00'
        + INTERVAL '45 minutes') AT TIME ZONE 'UTC' AS devolver_utc;
```

**Comprobación esperada:** Resultado: 2026-12-17 13:45:00. La salida representa el reloj de UTC; no contiene un sufijo de zona porque AT TIME ZONE aquí devuelve un timestamp sin zona.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Retirada UTC 19 dic 03:30 y local 18 dic 23:30.
- **Intermedia:** + INTERVAL '90 minutes' da 19 dic 01:00 local.
- **Difícil:** En UTC devolución 05:00, mismo instante, diferencia local de fecha no significa distinto préstamo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
