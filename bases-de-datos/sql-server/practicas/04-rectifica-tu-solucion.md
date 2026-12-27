# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-variables-fechas-y-decisiones.md) · [Volver a las pistas](./04-pistas.md)

El 13 da «Vence hoy» y el 12 «En plazo». El vencimiento sigue siendo 2026-12-13.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** DATEADD(day,2,recepcion) da 22 dic.
- **Intermedia:** 21 En plazo,22 Vence hoy,23 Vencido.
- **Difícil:** Condiciones >,=,ELSE se excluyen y cubren casos de fecha válida; prueba las tres por separado.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
