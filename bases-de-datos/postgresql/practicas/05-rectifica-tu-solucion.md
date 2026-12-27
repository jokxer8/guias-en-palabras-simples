# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-altas-y-cambios-con-returning.md) · [Volver a las pistas](./05-pistas.md)

Usa `WHERE id = 9 RETURNING id, ubicacion` dentro de la transacción. No retorna filas; el ID 1 sigue en estante A.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** INSERT INTO entregas_practica(articulo,ubicacion) VALUES (...) RETURNING id,ubicacion devuelve dos filas.
- **Intermedia:** Identifica ID de Regla devuelto, BEGIN UPDATE con RETURNING, ROLLBACK vuelve C.
- **Difícil:** ID inexistente devuelve cero filas; comprueba existencia y estado final.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

RETURNING devuelve filas afectadas, no promesa de ID consecutivo. ROLLBACK restaura datos, secuencias pueden dejar huecos.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Crea entregas_practica según el ejemplo en sesión nueva, vacía.
INSERT INTO entregas_practica(articulo,ubicacion) VALUES('Lápiz','A'),('Regla','C') RETURNING id,ubicacion;
SELECT id,articulo,ubicacion FROM entregas_practica ORDER BY id;
BEGIN;
UPDATE entregas_practica SET ubicacion='B' WHERE articulo='Regla' RETURNING id,ubicacion;
ROLLBACK;
SELECT id,articulo,ubicacion FROM entregas_practica ORDER BY id;
SELECT id FROM entregas_practica WHERE id=999;
-- Solo si SELECT anterior vacío en esta copia:
UPDATE entregas_practica SET ubicacion='B' WHERE id=999 RETURNING id,ubicacion;
SELECT id,articulo,ubicacion FROM entregas_practica ORDER BY id;
~~~
