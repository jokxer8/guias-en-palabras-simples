# 12 · Rectifica tu solución

[Capítulo](../capitulos/12-separa-roles-privacidad-y-operacion.md) · [Pistas](12-pistas.md)

Vista con `codigo` y `existencias`; un SELECT sobre ella debe responder, y leer la tabla con `precio` debe fallar. Si el usuario de prueba ya tiene acceso general a datos, la prueba no demuestra aislamiento. Anota usuario, rol, objeto y resultado; mantén separadas las pruebas de restauración y auditoría.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** CREATE VIEW dbo.insumos_almacen AS SELECT codigo,existencias FROM dbo.insumos; lote independiente.
- **Intermedia:** Con permiso SELECT sobre vista, consultar vista debe pasar y consultar coste_interno de tabla debe denegarse.
- **Difícil:** Revisar identidad, roles, permisos efectivos y propiedad con administrador; no usar administrador como lector; cifrado y respaldos son controles distintos.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
