# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-lee-y-resume-atributos-jsonb.md) · [Pistas](./06-pistas.md)

`SELECT COUNT(*) FROM eventos06 WHERE detalle->'equipo'->>'tipo' = 'sensor';` devuelve 1.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** 1 y 4 sensor; 2 y 3 NULL.
- **Intermedia:** Norte 2, sur 1, sin zona 1.
- **Difícil:** WHERE detalle->'equipo'->>'tipo'='sensor' devuelve 2; total 4; otros 2 desconocidos.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

-> conserva JSONB; ->> extrae texto; ruta ausente produce NULL. COALESCE etiqueta zona, no inventa un tipo.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Prepara eventos06 del ejemplo.
INSERT INTO eventos06 VALUES(4,'{"zona":"sur","equipo":{"tipo":"sensor"}}'::jsonb);
SELECT id,detalle->'equipo'->>'tipo' AS tipo FROM eventos06 ORDER BY id;
SELECT COALESCE(detalle->>'zona','sin zona') AS zona,COUNT(*) FROM eventos06 GROUP BY zona ORDER BY zona;
SELECT COUNT(*) FROM eventos06 WHERE detalle->'equipo'->>'tipo'='sensor';
SELECT COUNT(*) FROM eventos06;
~~~
