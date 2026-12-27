# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-combina-conjuntos.md) · [Volver a las pistas](./05-pistas.md)

`SELECT codigo FROM tarde EXCEPT SELECT codigo FROM manana ORDER BY codigo;` → D4.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** INTERSECT devuelve B2,C3,D4.
- **Intermedia:** EXCEPT mañana menos tarde devuelve A1; UNION ALL tiene 8 apariciones.
- **Difícil:** Tarde menos mañana no devuelve códigos; la intersección conserva los mismos tres en ambos sentidos.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
