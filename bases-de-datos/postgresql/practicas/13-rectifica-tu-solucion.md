# 13 · Rectifica tu solución

[Capítulo](../capitulos/13-practica-facil-consulta-una-estacion.md) · [Pistas](13-pistas.md)

La consulta lista solo Puerto con 5; el total de las tres estaciones es 6. Una comprobación de cada concepto: base/rol (01), zona horaria (03), cero es un número y NULL significa ausencia (04), RETURNING muestra filas modificadas (05), JSONB extrae un campo (06), GROUP BY o ventana (06–07), disparador verifica un estado a partir de una operación (08), CSV abre y compara sus filas (09), rol limita columnas (10), restauración aislada compara filas (11), disponibilidad exige prueba independiente (12). Los tipos de 02 ayudan a evitar guardar números como texto. Guarda consulta, salida y tus decisiones; no marques comprobaciones de motor como ejecutadas si solo las describiste.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Norte1,Este2,Plaza5.
- **Intermedia:** Este2,Plaza5; suma global 8.
- **Difícil:** 3 con bicicletas,1 sin, total 4 estaciones; SUM=8 no COUNT=4.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

WHERE >0 conserva 3 estaciones. SUM cuenta bicicletas, COUNT(*) estaciones; umbral >= incluye igualdad.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
CREATE TEMP TABLE estaciones(nombre text,bicicletas integer);
INSERT INTO estaciones VALUES('Norte',1),('Plaza',5),('Río',0),('Este',2);
SELECT nombre,bicicletas FROM estaciones WHERE bicicletas>0 ORDER BY bicicletas,nombre;
SELECT nombre,bicicletas FROM estaciones WHERE bicicletas>=2 ORDER BY bicicletas,nombre;
SELECT SUM(bicicletas) FROM estaciones;
SELECT COUNT(*) FROM estaciones WHERE bicicletas>0;
SELECT COUNT(*) FROM estaciones WHERE bicicletas=0;
SELECT COUNT(*) FROM estaciones;
~~~
