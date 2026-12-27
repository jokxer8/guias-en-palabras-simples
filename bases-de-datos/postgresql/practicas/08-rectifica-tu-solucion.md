# 08 · Rectifica tu solución

[← Enunciado](../capitulos/08-calcula-el-estado-con-un-disparador.md)

Con ID 3 y 1 plaza esperas con plazas. Después de UPDATE estaciones_lab08 SET plazas = 0 WHERE id = 3; las tres filas deben decir llena. Verifica también que el recuento de filas siga siendo tres.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** 3 con plazas,4 llena al insertar.
- **Intermedia:** UPDATE ... WHERE id=3 cambia a llena; 4 sigue llena.
- **Difícil:** BEGIN UPDATE 4 a 1 da con plazas; ROLLBACK restaura 0/llena. Negativos no se rechazan con la función actual; no inventar regla aplicada.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
