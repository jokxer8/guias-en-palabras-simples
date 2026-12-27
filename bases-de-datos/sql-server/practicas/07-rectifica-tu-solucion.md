# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-convierte-json-y-xml-en-filas.md) · [Pistas](./07-pistas.md)

`SELECT SUM(total) AS total FROM OPENJSON(@j) WITH (total decimal(8,2) '$.total');` devuelve 20.00.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** OPENJSON con WITH (id int '$.id', total decimal(8,2) '$.total') devuelve 1/5,2/7,3/8.
- **Intermedia:** XML nodes y value devuelven mismas filas, suma20.
- **Difícil:** XML 2/9, suma22; JSON permanece20; registra discrepancia y confirma fuente autorizada.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
