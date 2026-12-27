# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-pregunta-si-existe-una-fila.md) · [Pistas](./07-pistas.md)

Deja solo `WHERE s.equipo_id = e.id` dentro de `NOT EXISTS`. Debe salir Lab, ya que Biblioteca conserva la solicitud 12.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** EXISTS con estado='cerrada': Aula,Biblioteca,Lab.
- **Intermedia:** NOT EXISTS con estado='abierta': Biblioteca,Lab.
- **Difícil:** Dos EXISTS con estados distintos: Aula. Lab no tiene abierta pero sí cerrada.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
