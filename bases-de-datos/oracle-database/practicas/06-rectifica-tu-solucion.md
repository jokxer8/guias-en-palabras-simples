# 06 · Rectifica tu solución

[← Capítulo 06](../capitulos/06-funciones-estadisticas-y-ventanas.md) · [Capítulos](../capitulos/README.md)

Añade la fila al final de la CTE de cada consulta antes del paréntesis de cierre:

```sql
UNION ALL SELECT 5, 'Arte', 30 FROM dual
```

El resumen produce dos filas, Arte: 2 filas, 2 conocidos, total 60 y promedio 30; Libros no cambia. El detalle tiene cinco filas. En Arte la posición 1 es el ID 4 y la posición 2 es ID 5, porque el importe empata y el identificador menor se ordena primero. En ambas filas el total de Arte es 60, no dos totales independientes.

**Resultados esperados; ejecución pendiente.**
