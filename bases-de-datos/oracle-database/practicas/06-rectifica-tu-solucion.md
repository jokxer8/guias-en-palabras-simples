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

## Diagnóstico de la regla y repetición breve

COUNT(*) cuenta 0, SUM y AVG miden importes; GROUP BY reduce filas; ROW_NUMBER con PARTITION BY y orden estable conserva detalle.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
WITH importes AS (SELECT 10 monto FROM DUAL UNION ALL SELECT 20 FROM DUAL)
SELECT COUNT(*) cantidad,SUM(monto) total,AVG(monto) promedio FROM importes;
WITH importes AS (SELECT 'A' grupo,3 monto FROM DUAL UNION ALL SELECT 'A',5 FROM DUAL UNION ALL SELECT 'B',2 FROM DUAL UNION ALL SELECT 'B',8 FROM DUAL)
SELECT grupo,COUNT(*) cantidad,SUM(monto) total,AVG(monto) promedio FROM importes GROUP BY grupo ORDER BY grupo;
WITH importes AS (SELECT 1 id,'A' grupo,3 monto FROM DUAL UNION ALL SELECT 2,'A',5 FROM DUAL UNION ALL SELECT 3,'B',2 FROM DUAL UNION ALL SELECT 4,'B',8 FROM DUAL UNION ALL SELECT 5,'A',5 FROM DUAL)
SELECT id,grupo,monto,ROW_NUMBER() OVER(PARTITION BY grupo ORDER BY monto DESC,id) posicion FROM importes ORDER BY grupo,posicion;
~~~

Fácil 2/30/15. Media A2/8/4,B2/10/5. Difícil A IDs2,5,1; B4,3. La ventana mantiene cinco filas, los dos resúmenes por grupo no mantienen detalle. Si se omite desempate, IDs2 y5 pueden intercambiarse. Para cotejar resumen del caso difícil, reemplaza SELECT final por GROUP BY grupo con COUNT/SUM/AVG (A3/13/13÷3,B2/10/5).
