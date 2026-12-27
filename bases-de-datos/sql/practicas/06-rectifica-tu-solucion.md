# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-relaciona-tablas-sin-perder-filas.md) · [Pistas](./06-pistas.md)

En el segundo SELECT, cambia ON a `ON s.equipo_id = e.id AND s.estado = 'abierta'`. El resultado es Aula/1, Biblioteca/0, Lab/0.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** INNER JOIN devuelve solicitudes 10,11,13 del Aula, 12 de Biblioteca y 14 de Patio.
- **Intermedia:** LEFT JOIN con estado en ON, COUNT(s.id): Aula 2, Biblioteca 0, Lab 0, Patio 0.
- **Difícil:** Todos: Aula 3, Biblioteca 1, Lab 0, Patio 1; suma 5. COUNT(*) contaría 1 para Lab.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
