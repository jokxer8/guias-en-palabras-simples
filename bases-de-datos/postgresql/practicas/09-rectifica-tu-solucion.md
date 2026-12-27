# 09 · Rectifica tu solución

[← Enunciado](../capitulos/09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md)

Con 3 solo queda Sur,4. El CSV tiene dos líneas: el encabezado nombre,plazas y esa fila. El archivo original conserva Norte y Sur.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** EXECUTE minimo_plazas_lab09 (3) da Oeste 3, Sur 4.
- **Intermedia:** \copy (SELECT nombre,plazas ... WHERE plazas>=3 ORDER BY nombre) TO archivo-nuevo.csv WITH (FORMAT csv, HEADER true); dos filas más encabezado.
- **Difícil:** Mínimo 5 devuelve cero; sólo encabezado es válido si coincide con consulta.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Parámetro de PREPARE es valor. \copy escribe del lado cliente; no sobrescribas. ORDER BY mismo en ambos informes.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Prepara estaciones_lab09 y PREPARE minimo_plazas_lab09 del capítulo.
INSERT INTO estaciones_lab09 VALUES('Oeste',3),('Centro',1);
EXECUTE minimo_plazas_lab09(3);
-- En psql, ejecuta como comando cliente en línea propia:
\copy (SELECT nombre,plazas FROM estaciones_lab09 WHERE plazas>=3 ORDER BY nombre) TO 'archivo-nuevo.csv' WITH(FORMAT csv,HEADER true)
EXECUTE minimo_plazas_lab09(5);
-- Si exportas también el mínimo 5, usa otro nombre; conserva archivo anterior.
~~~
