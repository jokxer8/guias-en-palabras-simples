# Rectifica tu solución · 02

[Volver al capítulo](../capitulos/02-tipos-conversiones-y-texto-unicode.md)

```sql
SELECT v.precio_texto,
       TRY_CONVERT(decimal(8,2), v.precio_texto) AS importe
FROM (VALUES (N'19.90'), (N'pendiente')) AS v(precio_texto);
```

Busca el par **19.90 → 19.90** y el par **pendiente → NULL**. No necesitas que salgan en un orden concreto: aquí no hay `ORDER BY`. El texto de la primera columna permite identificar el valor inválido.
