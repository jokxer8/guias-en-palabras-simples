# 10 · Rectifica tu solución

[Volver al capítulo](../capitulos/10-ordena-y-detecta-duplicados.md)

Cambia `id DESC` dentro de `OVER` por `id ASC`. Espera 1/A y 3/B.

Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** CTE ROW_NUMBER con DESC y WHERE n=1: 4 B,5 C,6 A.
- **Intermedia:** ASC y n=1: 1 A,3 B,5 C.
- **Difícil:** DESC con n>1: 1 A,2 A,3 B; SELECT completo sigue con 6 filas; no DELETE.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
