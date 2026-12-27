# 10 · Rectifica tu solución

[Capítulo](../capitulos/10-limita-un-rol-a-los-datos-que-necesita.md) · [Pistas](10-pistas.md)

`GRANT SELECT (actividad) ON TABLE agenda_guias_10 TO lector_guias_10;` permite leer la actividad en el rol simulado; una consulta de `telefono` se rechaza. Deshaz cada ejecución.

Compara primero con tu predicción y explica qué condición hizo cambiar, o no, el resultado.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** GRANT SELECT(titulo) ON TABLE ... TO rol; desde rol SELECT titulo permitido.
- **Intermedia:** GRANT SELECT(codigo) permite ambos; SELECT codigo,titulo debe pasar.
- **Difícil:** SELECT contacto denegado; transacción abortada requiere ROLLBACK, prueba separada. Verifica rol y tabla ausentes después como administrador; no concedas SELECT de tabla.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

GRANT SELECT(titulo) concede columna concreta, no toda tabla; con SET ROLE verifica identidad y denegación. Mantén contacto fuera de evidencia pública.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Papel, o administrador de laboratorio autorizado con nombres nuevos y transacción:
BEGIN;
CREATE TABLE materiales(codigo int,titulo text,contacto text);
INSERT INTO materiales VALUES(1,'Atlas','ficticio@example.invalid');
CREATE ROLE lector_material_lab NOLOGIN;
GRANT SELECT(titulo) ON TABLE materiales TO lector_material_lab;
GRANT SELECT(codigo) ON TABLE materiales TO lector_material_lab;
SET ROLE lector_material_lab;
SELECT codigo,titulo FROM materiales;
-- Ensaya SELECT contacto FROM materiales; debe denegarse; provoca aborto de transacción.
ROLLBACK;
-- Ya desde identidad inicial, verificar ausencia de objetos del ensayo; no publicar contacto.
~~~
