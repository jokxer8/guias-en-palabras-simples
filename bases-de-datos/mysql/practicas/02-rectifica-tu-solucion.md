# 02 · Rectifica tu solución

[Volver al capítulo](../capitulos/02-elige-tipos-para-precios-texto-y-datos-ausentes.md)

Ejecuta la consulta en la misma sesión del capítulo, con la tabla temporal ya cargada:

~~~sql
SELECT nombre FROM menu_tipos WHERE precio = 0;
~~~

Resultado esperado: **Agua de cortesía**.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** WHERE precio IS NULL devuelve 3,5.
- **Intermedia:** WHERE precio IS NOT NULL devuelve 1,2,4; las fechas conservan .125,.250,.125.
- **Difícil:** DECIMAL preserva escala exacta; WHERE precio=0 devuelve 2,4, distinto de 3,5; no convertir NULL en cero.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

IS NULL identifica ausencia; =0 confirma valor gratuito. DATETIME(3) conserva milisegundos; DECIMAL evita aproximación binaria de dinero.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- En sesión nueva, prepara menu_tipos como en el ejemplo, conserva filas 1 a 3.
INSERT INTO menu_tipos VALUES(4,'Té limón',0.00,'2026-12-17 08:01:00.125'),(5,'Jugo',NULL,'2026-12-17 08:02:00.250');
SELECT id,nombre FROM menu_tipos WHERE precio IS NULL ORDER BY id;
SELECT id,nombre,precio,recibido FROM menu_tipos WHERE precio IS NOT NULL ORDER BY id;
SELECT id,nombre FROM menu_tipos WHERE precio=0 ORDER BY id;
SELECT id,nombre FROM menu_tipos WHERE precio IS NULL ORDER BY id;
~~~
