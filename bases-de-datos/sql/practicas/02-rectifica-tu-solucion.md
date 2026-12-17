# 02 · Rectifica tu solución: Nombra columnas y entiende los tipos y NULL

[Vuelve al capítulo](../capitulos/02-nombra-columnas-tipos-y-null.md)

Después de ejecutar la preparación del capítulo, usa:

```sql
SELECT codigo FROM inventario WHERE revisiones = 0;
SELECT codigo FROM inventario WHERE revisiones = NULL;
```

La primera consulta devuelve `007`. La segunda no devuelve filas, porque la comparación con `NULL` no da verdadero.
