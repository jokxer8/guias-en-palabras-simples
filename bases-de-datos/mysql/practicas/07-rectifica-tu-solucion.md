# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-limpia-texto-y-convierte-una-hora.md) · [Pistas](./07-pistas.md)

El día local es 2026-12-19 (01:00 local). `COALESCE(NULLIF(TRIM(NULL),''),'sin canal')` devuelve «sin canal».


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** COALESCE(NULLIF(TRIM(valor),''),'sin canal') devuelve teléfono,sin canal,sin canal.
- **Intermedia:** DATE(CONVERT_TZ(...,'+00:00','-04:00')) devuelve 19 y 20 dic.
- **Difícil:** Cortar primero daría 20 en ambos; con +02 ambos son 20 dic.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
