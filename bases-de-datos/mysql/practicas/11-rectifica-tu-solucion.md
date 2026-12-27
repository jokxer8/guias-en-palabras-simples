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
