# 03 · Rectifica tu solución: Ordena y filtra resultados

[Vuelve al capítulo](../capitulos/03-ordena-y-filtra-resultados.md)

Después de ejecutar la preparación del capítulo, usa:

```sql
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias <= 3
ORDER BY dias ASC, id DESC;
SELECT id FROM prestamos WHERE tema = 'cocina' AND dias BETWEEN 2 AND 5
ORDER BY dias, id;
```

La primera consulta devuelve `3, 1`. La segunda devuelve `1, 4`, incluidos los dos extremos.
