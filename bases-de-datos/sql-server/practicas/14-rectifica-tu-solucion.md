# 14 · Rectifica tu solución

[Capítulo](../capitulos/14-practica-intermedia-reporte-de-movimientos.md) · [Pistas](14-pistas.md)

```sql
CREATE TABLE #piezas (id int PRIMARY KEY, nombre nvarchar(40));
CREATE TABLE #movimientos (pieza int, cantidad int);
INSERT INTO #piezas VALUES (1,N'arandela'),(2,N'tuerca'),(3,N'tornillo');
INSERT INTO #movimientos VALUES (1,10),(1,-4),(1,-2),(2,7),(2,-1);
SELECT p.nombre, SUM(CASE WHEN m.cantidad > 0 THEN m.cantidad ELSE 0 END) AS entradas,
 SUM(CASE WHEN m.cantidad < 0 THEN -m.cantidad ELSE 0 END) AS salidas,
 COALESCE(SUM(m.cantidad),0) AS neto
FROM #piezas AS p LEFT JOIN #movimientos AS m ON p.id=m.pieza
GROUP BY p.id,p.nombre ORDER BY p.id;
SELECT SUM(cantidad) AS neto_general FROM #movimientos;
```
Arandela: entradas 10, salidas 6, neto 4; tuerca: 7, 1, 6; tornillo: 0, 0, 0. Arandela tiene más salidas; el neto general es 10. INNER JOIN excluiría tornillo y ocultaría una pieza del catálogo.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Cable2,fusible0,soporte0.
- **Intermedia:** Cable entradas6 salidas4, fusible3 y3, soporte0 y0.
- **Difícil:** Global2; fusible tiene movimientos aunque neto0, soporte ninguno. Verifica conteos además de sumas.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

LEFT JOIN conserva C. SUM neto y COUNT(m.id) separan ausencia/compensación; CASE suma entradas/salidas filtradas.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
CREATE TABLE #piezas31(id int PRIMARY KEY,nombre nvarchar(40));
CREATE TABLE #mov31(pieza int,cantidad int);
INSERT INTO #piezas31 VALUES(1,N'cable'),(2,N'fusible'),(3,N'soporte');
INSERT INTO #mov31 VALUES(1,6),(1,-4),(2,3),(2,-3);
SELECT p.nombre,COALESCE(SUM(m.cantidad),0) AS neto FROM #piezas31 p LEFT JOIN #mov31 m ON p.id=m.pieza GROUP BY p.id,p.nombre ORDER BY p.id;
SELECT p.nombre,COALESCE(SUM(CASE WHEN m.cantidad>0 THEN m.cantidad ELSE 0 END),0) AS entradas,
COALESCE(SUM(CASE WHEN m.cantidad<0 THEN -m.cantidad ELSE 0 END),0) AS salidas,
COUNT(m.pieza) AS numero_movimientos
FROM #piezas31 p LEFT JOIN #mov31 m ON p.id=m.pieza GROUP BY p.id,p.nombre ORDER BY p.id;
SELECT SUM(cantidad) AS neto_general FROM #mov31;
~~~
