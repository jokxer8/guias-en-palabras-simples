# 09 · Rectifica tu solución

[← Enunciado](../capitulos/09-compara-lecturas-y-planes-con-un-indice.md)

Hay 990 unidades de Tinta. El plan puede diferir porque hay muchas coincidencias; incluso si el plan coincide, no implica que haga la misma cantidad de trabajo. No se exige un operador ni una cantidad fija de lecturas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Papel 10.
- **Intermedia:** Antes/después total10; comparar mensajes IO y plan observado, no inventar ahorro.
- **Difícil:** Tinta990; plan puede escanear por selectividad, registrar lecturas y versión reales.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
