# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-resume-pedidos-y-clientes.md) · [Pistas](./06-pistas.md)

Antes de ORDER BY, agrega `HAVING COUNT(p.id) >= 2`. Solo sale Marta.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Marta 2, Luis 2, Ana 0, Noa 0.
- **Intermedia:** GROUP BY cliente HAVING COUNT(p.id)>=2: Marta 40, Luis 22.
- **Difícil:** 4 clientes, 2 sin pedidos; suma 4 pedidos, importe 62; COUNT(*) da 1 para cliente vacío.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

COUNT(p.id) ignora fila sin pago; COUNT(*) la cuenta. COALESCE SUM expresa cero de informe, sin alterar datos. HAVING COUNT >=2.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Prepara clientes06 y pedidos06 usando el capítulo.
INSERT INTO clientes06 VALUES(4,'Noa');
INSERT INTO pedidos06 VALUES(13,2,10.00);
SELECT c.id,c.nombre,COUNT(p.id) AS pedidos FROM clientes06 c LEFT JOIN pedidos06 p ON p.cliente_id=c.id GROUP BY c.id,c.nombre ORDER BY c.id;
SELECT c.nombre,COALESCE(SUM(p.monto),0) AS total FROM clientes06 c LEFT JOIN pedidos06 p ON p.cliente_id=c.id GROUP BY c.id,c.nombre HAVING COUNT(p.id)>=2 ORDER BY c.id;
SELECT c.nombre,COUNT(*) AS filas_union,COUNT(p.id) AS pedidos FROM clientes06 c LEFT JOIN pedidos06 p ON p.cliente_id=c.id GROUP BY c.id,c.nombre ORDER BY c.id;
SELECT COUNT(*),SUM(monto) FROM pedidos06;
~~~
