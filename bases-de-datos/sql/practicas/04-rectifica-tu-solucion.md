# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-agrupa-y-filtra-grupos.md) · [Volver a las pistas](./04-pistas.md)

Reemplaza HAVING por `HAVING COUNT(minutos) >= 2`. Solo queda Este.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** Este 2, Norte 2, Sur 3 mediante WHERE estado='hecha' y GROUP BY sala.
- **Intermedia:** Este 30/2 y Sur 40/2 con HAVING COUNT(minutos)>=2.
- **Difícil:** Sur tiene 3 filas y 2 mediciones, Norte 2 y 1; no se deben rellenar NULL con cero sin criterio.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
