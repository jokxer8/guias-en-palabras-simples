# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-lee-y-resume-atributos-jsonb.md) · [Pistas](./06-pistas.md)

`SELECT COUNT(*) FROM eventos06 WHERE detalle->'equipo'->>'tipo' = 'sensor';` devuelve 1.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** 1 y 4 sensor; 2 y 3 NULL.
- **Intermedia:** Norte 2, sur 1, sin zona 1.
- **Difícil:** WHERE detalle->'equipo'->>'tipo'='sensor' devuelve 2; total 4; otros 2 desconocidos.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
