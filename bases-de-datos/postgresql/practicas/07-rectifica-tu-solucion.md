# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-organiza-consultas-con-cte-y-ventanas.md) · [Pistas](./07-pistas.md)

Añade `, ordenadas AS (SELECT id,zona,monto, ROW_NUMBER() OVER (PARTITION BY zona ORDER BY monto DESC,id) AS posicion FROM ventas)` después de la primera CTE y consulta `SELECT id,zona,monto FROM ordenadas WHERE posicion=1 ORDER BY zona;`. Salen los IDs 2 y 3.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Norte: 2,4,1 con posiciones 1,2,3; Sur 5,3.
- **Intermedia:** CTE con ranking y WHERE posicion=1 devuelve 2 y 5.
- **Difícil:** ASC devuelve 1 y 3; cada grupo se numera a partir de las filas disponibles.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

PARTITION BY agrupa ventana sin reducir filas; ORDER BY monto DESC,id evita empate no definido. Filtrar resultado requiere etapa CTE externa.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
WITH ventas(id,zona,monto) AS (VALUES(1,'norte',20),(2,'norte',50),(3,'sur',12),(4,'norte',50),(5,'sur',30))
SELECT id,zona,monto,ROW_NUMBER() OVER(PARTITION BY zona ORDER BY monto DESC,id) posicion FROM ventas ORDER BY zona,posicion;
WITH ventas(id,zona,monto) AS (VALUES(1,'norte',20),(2,'norte',50),(3,'sur',12),(4,'norte',50),(5,'sur',30)), ranking AS (SELECT id,zona,monto,ROW_NUMBER() OVER(PARTITION BY zona ORDER BY monto DESC,id) posicion FROM ventas)
SELECT id,zona,monto FROM ranking WHERE posicion=1 ORDER BY zona;
WITH ventas(id,zona,monto) AS (VALUES(1,'norte',20),(2,'norte',50),(3,'sur',12),(4,'norte',50),(5,'sur',30)), ranking AS (SELECT id,zona,monto,ROW_NUMBER() OVER(PARTITION BY zona ORDER BY monto ASC,id) posicion FROM ventas)
SELECT id,zona,monto FROM ranking WHERE posicion=1 ORDER BY zona;
~~~
