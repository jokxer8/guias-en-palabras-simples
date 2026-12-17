# Rectifica tu solución · 03

[Volver al capítulo](../capitulos/03-consultas-alias-orden-y-paginacion.md)

En la consulta del capítulo, cambia solo la última línea:

```sql
OFFSET 2 ROWS FETCH NEXT 2 ROWS ONLY;
```

La página 2 contiene **101 · Piñón · 24.50**. Hay tres filas tras filtrar; las dos primeras ya aparecieron en la página 1. `FETCH NEXT 2` devuelve como máximo dos filas, sin inventar otra.
