# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-tiempo-zonas-e-intervalos.md)

```sql
SELECT (TIMESTAMPTZ '2026-12-17 09:00:00-04:00'
        + INTERVAL '45 minutes') AT TIME ZONE 'UTC' AS devolver_utc;
```

**Comprobación esperada:** Resultado: 2026-12-17 13:45:00. La salida representa el reloj de UTC; no contiene un sufijo de zona porque AT TIME ZONE aquí devuelve un timestamp sin zona.
