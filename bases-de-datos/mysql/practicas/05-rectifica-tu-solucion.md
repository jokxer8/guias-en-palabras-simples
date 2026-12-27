# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-cambia-filas-y-verifica.md) · [Volver a las pistas](./05-pistas.md)

`START TRANSACTION; INSERT INTO guia_prestamos VALUES (24,'Guía',1); SELECT id,unidades FROM guia_prestamos WHERE id=24; COMMIT;`. La consulta final lista 21/2, 22/4 y 24/1. No repitas con el mismo ID.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** START TRANSACTION; UPDATE ... WHERE id=22; SELECT; ROLLBACK; 22 vuelve a 4.
- **Intermedia:** START TRANSACTION; INSERT INTO guia_prestamos VALUES (24,'Guía',1); COMMIT; ID24 existe.
- **Difícil:** DELETE WHERE id=99 no afecta; DELETE WHERE id=21 se ve dentro y revierte; quedan 21,22,24.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Use WHERE id y lea antes/después; 99 afecta 0. COMMIT previo persiste, ROLLBACK solo cambios pendientes; evitar DDL.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Prepara guia_prestamos con las filas iniciales21 y22, antes de la transacción guiada.
START TRANSACTION;
UPDATE guia_prestamos SET unidades=5 WHERE id=22;
SELECT * FROM guia_prestamos ORDER BY id;
ROLLBACK;
SELECT * FROM guia_prestamos ORDER BY id;
START TRANSACTION;
INSERT INTO guia_prestamos VALUES(24,'Guía',1);
COMMIT;
SELECT * FROM guia_prestamos WHERE id=24;
START TRANSACTION;
DELETE FROM guia_prestamos WHERE id=99;
SELECT id FROM guia_prestamos WHERE id=99; -- salida vacía, contrasta la lista completa
DELETE FROM guia_prestamos WHERE id=21;
SELECT * FROM guia_prestamos ORDER BY id;
ROLLBACK;
SELECT * FROM guia_prestamos ORDER BY id;
~~~
