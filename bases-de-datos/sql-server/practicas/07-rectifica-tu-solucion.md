# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-convierte-json-y-xml-en-filas.md) · [Pistas](./07-pistas.md)

`SELECT SUM(total) AS total FROM OPENJSON(@j) WITH (total decimal(8,2) '$.total');` devuelve 20.00.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** OPENJSON con WITH (id int '$.id', total decimal(8,2) '$.total') devuelve 1/5,2/7,3/8.
- **Intermedia:** XML nodes y value devuelven mismas filas, suma20.
- **Difícil:** XML 2/9, suma22; JSON permanece20; registra discrepancia y confirma fuente autorizada.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

OPENJSON WITH y XML nodes/value transforman estructura en filas; igual número de filas no asegura igualdad de valores.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
DECLARE @j nvarchar(max)=N'[{"id":1,"total":5},{"id":2,"total":7},{"id":3,"total":8}]';
SELECT id,total FROM OPENJSON(@j) WITH(id int '$.id',total decimal(8,2) '$.total') ORDER BY id;
DECLARE @x xml=N'<pedidos><pedido id="1" total="5"/><pedido id="2" total="7"/><pedido id="3" total="8"/></pedidos>';
SELECT p.n.value('(@id)[1]','int') AS id,p.n.value('(@total)[1]','decimal(8,2)') AS total FROM @x.nodes('/pedidos/pedido') p(n) ORDER BY id;
DECLARE @x_cambio xml=N'<pedidos><pedido id="1" total="5"/><pedido id="2" total="9"/><pedido id="3" total="8"/></pedidos>';
SELECT p.n.value('(@id)[1]','int') AS id,p.n.value('(@total)[1]','decimal(8,2)') AS total FROM @x_cambio.nodes('/pedidos/pedido') p(n) ORDER BY id;
~~~
