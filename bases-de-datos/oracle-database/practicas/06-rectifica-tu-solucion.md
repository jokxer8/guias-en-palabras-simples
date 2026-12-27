# 06 · Rectifica tu solución

[← Capítulo 06](../capitulos/06-funciones-estadisticas-y-ventanas.md) · [Capítulos](../capitulos/README.md)

Añade la fila al final de la CTE de cada consulta antes del paréntesis de cierre:

```sql
UNION ALL SELECT 5, 'Arte', 30 FROM dual
```

El resumen produce dos filas, Arte: 2 filas, 2 conocidos, total 60 y promedio 30; Libros no cambia. El detalle tiene cinco filas. En Arte la posición 1 es el ID 4 y la posición 2 es ID 5, porque el importe empata y el identificador menor se ordena primero. En ambas filas el total de Arte es 60, no dos totales independientes.

**Resultados esperados; ejecución pendiente.**


## Rectificación de los tres retos 3.0

Primero 30 y 15. A 2/8/4, B 2/10/5. Ventana mantiene filas individuales y desempate por ID; el resumen reduce a dos grupos.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/06-funciones-estadisticas-y-ventanas.md)
