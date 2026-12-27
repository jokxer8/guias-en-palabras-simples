# 08 · Rectifica tu solución

[← Enunciado](../capitulos/08-calcula-el-estado-con-un-disparador.md)

Con ID 3 y 1 plaza esperas con plazas. Después de UPDATE estaciones_lab08 SET plazas = 0 WHERE id = 3; las tres filas deben decir llena. Verifica también que el recuento de filas siga siendo tres.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** 3 con plazas,4 llena al insertar.
- **Intermedia:** UPDATE ... WHERE id=3 cambia a llena; 4 sigue llena.
- **Difícil:** BEGIN UPDATE 4 a 1 da con plazas; ROLLBACK restaura 0/llena. Negativos no se rechazan con la función actual; no inventar regla aplicada.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

BEFORE INSERT OR UPDATE modifica NEW antes de guardar; disparador de etiqueta no impone CHECK de dominio. ROLLBACK restaura valor y etiqueta.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Prepara tabla estaciones_lab08, función y disparador del capítulo en sesión nueva.
INSERT INTO estaciones_lab08(id,plazas) VALUES(3,2),(4,0);
SELECT id,plazas,estado FROM estaciones_lab08 WHERE id IN (3,4) ORDER BY id;
UPDATE estaciones_lab08 SET plazas=0 WHERE id=3;
SELECT id,plazas,estado FROM estaciones_lab08 WHERE id IN (3,4) ORDER BY id;
BEGIN;
UPDATE estaciones_lab08 SET plazas=1 WHERE id=4;
SELECT id,plazas,estado FROM estaciones_lab08 WHERE id IN (3,4) ORDER BY id;
ROLLBACK;
SELECT id,plazas,estado FROM estaciones_lab08 WHERE id IN (3,4) ORDER BY id;
~~~
