# 10 · Rectifica tu solución

[Capítulo](../capitulos/10-agrupa-cambios-con-una-transaccion.md) · [Pistas](10-pistas.md)

Con reversión, la segunda consulta devuelve 8 y 2. Con confirmación, devuelve 6 y 4. La suma de cajas sigue siendo 10.

Compara primero con tu predicción y explica qué condición hizo cambiar, o no, el resultado.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** BEGIN TRANSACTION; restar1 al id1 sumar1 al id2; 4 y4.
- **Intermedia:** ROLLBACK devuelve5 y3.
- **Difícil:** Dos cajas: 3 y5, total8 igual inicial; ROLLBACK vuelve5 y3. Verificar filas completas.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

BEGIN TRAN conserva cambios pendientes; dos UPDATE con filtros correctos, ROLLBACK. Total igual no demuestra transferencia correcta.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
CREATE TABLE #Estantes31(id int,cajas int);
INSERT INTO #Estantes31 VALUES(1,5),(2,3);
BEGIN TRANSACTION;
UPDATE #Estantes31 SET cajas=cajas-1 WHERE id=1;
UPDATE #Estantes31 SET cajas=cajas+1 WHERE id=2;
SELECT * FROM #Estantes31 ORDER BY id;
ROLLBACK;
SELECT * FROM #Estantes31 ORDER BY id;
BEGIN TRANSACTION;
UPDATE #Estantes31 SET cajas=cajas-2 WHERE id=1;
UPDATE #Estantes31 SET cajas=cajas+2 WHERE id=2;
SELECT * FROM #Estantes31 ORDER BY id;
SELECT SUM(cajas) FROM #Estantes31;
ROLLBACK;
SELECT * FROM #Estantes31 ORDER BY id;
~~~
