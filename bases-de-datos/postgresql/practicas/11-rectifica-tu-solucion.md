# 11 · Rectifica tu solución

[Capítulo](../capitulos/11-restaura-una-copia-en-una-base-aislada.md) · [Pistas](11-pistas.md)

La copia anterior devuelve dos filas; la copia creada después del nuevo INSERT devuelve tres. Verifica los nombres con ORDER BY y no mezcles los destinos.

Compara primero con tu predicción y explica qué condición hizo cambiar, o no, el resultado.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** createdb origen/destino nuevos; pg_dump -Fc -f archivo nuevo origen; pg_restore -d destino archivo.
- **Intermedia:** SELECT id,nombre ... ORDER BY id y COUNT(*) coinciden; compara definición de tabla.
- **Difícil:** Origen cuatro, destino tres; no demuestra cuentas del clúster, archivos externos ni recuperación total.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

pg_dump -Fc una base; pg_restore --list inspecciona, no restaura. Verificar destino de prueba y cotejar filas, no solo conteo.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- En terminal, únicamente con laboratorio autorizado:
-- pg_dump -Fc -f cajas-nueva.dump origen_lab
-- pg_restore --list cajas-nueva.dump
-- pg_restore --exit-on-error -d destino_lab cajas-nueva.dump
-- En cada base confirma contexto y compara filas y definición:
SELECT current_database();
SELECT id,nombre FROM cajas ORDER BY id;
SELECT COUNT(*) FROM cajas;
-- Solo después y en origen: INSERT INTO cajas VALUES(4,'Guía');
-- origen esperado4 vs destino3; no incluye roles/otras bases.
~~~
