# 11 · Rectifica tu solución

[Volver al capítulo](../capitulos/11-consulta-vistas-e-inspecciona-planes.md)

`SELECT id FROM agenda WHERE sala='Sur' ORDER BY id;` devuelve 1 y 3. El índice no cambia la respuesta.

Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** WHERE sala='Este' devuelve 4.
- **Intermedia:** WHERE sala='Sur' ORDER BY id devuelve 1,3,5 en ambas.
- **Difícil:** EXPLAIN QUERY PLAN antes y después puede reflejar SCAN o SEARCH según decisión del motor; resultado idéntico no demuestra menor tiempo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
