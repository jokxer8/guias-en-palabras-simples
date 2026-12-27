# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-tablas-texto-y-null.md) · [Volver a las pistas](./04-pistas.md)

`SELECT id FROM solicitudes_practica WHERE NULLIF(btrim(nombre), '') IS NULL ORDER BY id;` → 2, 3.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** btrim(nombre) da Sol,'',NULL,Río.
- **Intermedia:** COALESCE(NULLIF(btrim(nombre),''),'(sin nombre)') para 2 y 3; era_nulo solo 3.
- **Difícil:** NULLIF(btrim(nombre),'') IS NULL devuelve 2,3; nombre IS NULL solo 3.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
