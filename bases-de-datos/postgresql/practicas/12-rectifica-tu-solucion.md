# 12 · Rectifica tu solución

[Capítulo](../capitulos/12-distingue-disponibilidad-respaldo-y-acceso-remoto.md) · [Pistas](12-pistas.md)

A: prueba con primario y reserva de laboratorio y registra tiempo y cambios pendientes; B: restaura una copia aislada y compara los registros antes del error; C: consulta un servidor de prueba autorizado y verifica qué ocurre si el enlace deja de estar disponible. Ninguna prueba sustituye las otras.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Reserva y procedimiento controlado de promoción para continuidad.
- **Intermedia:** Respaldo restaurado en base aislada para factura; FDW para consulta remota, no para recuperar copia.
- **Difícil:** Pruebas separadas: simular pérdida controlada, medir recuperación y resultado, contrastar consulta remota ante caída; replicación puede retrasarse o copiar error.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Réplica puede reproducir borrado, copia recuperable permite volver; FDW no es respaldo ni continuidad. No prometa pérdida cero.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Diseño de papel, no es comando de conmutación/instalación:
-- Caso 1 apagón: servicio de reserva, evidencia recuperación y retraso.
-- Caso 2 factura borrada: respaldo recuperable anterior, restauración aislada y cotejo de fila.
-- Caso 3 enlace caído: acceso remoto con consulta FDW autorizada, diagnóstico de conexión; no es respaldo.
-- Separa los resultados esperados de las mediciones que faltan.
~~~
