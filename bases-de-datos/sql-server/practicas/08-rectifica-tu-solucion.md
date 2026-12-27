# 08 · Rectifica tu solución

[← Enunciado](../capitulos/08-recibe-un-lote-en-un-procedimiento.md)

Cartón suma 7 y Tinta suma 3. No debe aparecer Papel: la primera variable no es una tabla permanente ni el procedimiento guarda lo recibido.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** A Papel5,Tinta1.
- **Intermedia:** B Cartón4,Tinta2, no Papel.
- **Difícil:** Entrada y salida suman 6 en cada caso; parámetro READONLY y variable declarada por llamada; no persiste almacenamiento.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
