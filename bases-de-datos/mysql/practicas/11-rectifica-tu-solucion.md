# 11 · Rectifica tu solución

[Volver al capítulo](../capitulos/11-respalda-y-restaura-una-copia.md)

El origen pasa a tres filas y el destino se mantiene en dos hasta una nueva restauración controlada.

Revisión documental con el manual oficial de MySQL 8.4. Ejecución pendiente.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** mysqldump con -u usuario -p origen > archivo-nuevo.sql y mysql -u usuario -p destino < archivo-nuevo.sql; nombres nuevos, no contraseña escrita.
- **Intermedia:** SELECT id,nombre FROM equipos ORDER BY id y SHOW CREATE TABLE equipos deben concordar.
- **Difícil:** Origen 4 filas y destino 3; no prueba recuperación de cuentas, otros archivos ni servidor completo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

mysqldump de origen a archivo único, importar hacia destino confirmado; comparación de esquema/filas. Copia no cubre cambios posteriores ni servidor entero.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- En papel: fuente origen_lab contiene equipos 1 Radio,2 Proyector,3 Altavoz.
-- En terminal (no en cliente SQL): mysqldump -u alumno_lab -p origen_lab > archivo-nuevo.sql
-- En terminal: mysql -u alumno_lab -p destino_lab < archivo-nuevo.sql
-- Antes de exportar y tras restaurar, en cada contexto autorizado:
SELECT DATABASE();
SHOW CREATE TABLE equipos;
SELECT id,nombre FROM equipos ORDER BY id;
SELECT COUNT(*) FROM equipos;
-- En origen autorizado después de restaurar: INSERT INTO equipos VALUES(4,'Lámpara');
-- vuelve a leer ambos: origen4, destino3.
~~~
