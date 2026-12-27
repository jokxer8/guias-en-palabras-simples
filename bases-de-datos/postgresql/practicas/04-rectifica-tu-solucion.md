# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-tablas-texto-y-null.md) · [Volver a las pistas](./04-pistas.md)

`SELECT id FROM solicitudes_practica WHERE NULLIF(btrim(nombre), '') IS NULL ORDER BY id;` → 2, 3.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** btrim(nombre) da Sol,'',NULL,Río.
- **Intermedia:** COALESCE(NULLIF(btrim(nombre),''),'(sin nombre)') para 2 y 3; era_nulo solo 3.
- **Difícil:** NULLIF(btrim(nombre),'') IS NULL devuelve 2,3; nombre IS NULL solo 3.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

btrim, NULLIF y COALESCE cambian presentación, no fuente; IS NULL sobre original distingue NULL de vacío tras recorte.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
CREATE TEMP TABLE solicitudes(id int,nombre text);
INSERT INTO solicitudes VALUES(1,'  Sol  '),(2,' '),(3,NULL),(4,'Río');
SELECT id,btrim(nombre) AS limpio FROM solicitudes ORDER BY id;
SELECT id,COALESCE(NULLIF(btrim(nombre),''),'(sin nombre)') AS mostrado,nombre IS NULL AS era_nulo FROM solicitudes ORDER BY id;
SELECT id FROM solicitudes WHERE NULLIF(btrim(nombre),'') IS NULL ORDER BY id;
SELECT id FROM solicitudes WHERE nombre IS NULL ORDER BY id;
~~~
