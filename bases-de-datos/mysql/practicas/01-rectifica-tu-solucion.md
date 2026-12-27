# Rectifica tu solución · Identifica tu servidor y la base seleccionada

[Volver al capítulo](../capitulos/01-identifica-tu-servidor-y-tu-base.md) · [Pistas](01-pistas.md)

VERSION() identifica el servidor en ambos casos. DATABASE() respeta el contexto de cada sesión, y seleccionar una base no crea la base ni altera sus tablas.

Si no coincide, vuelve al ejemplo inicial y verifica el contexto antes de repetir el cambio.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT VERSION(), DATABASE(); puede mostrar NULL como base.
- **Intermedia:** Misma versión, base B cafeteria_lab, A NULL; si no hay dos sesiones, lectura.
- **Difícil:** Contrasta contexto y servidor antes de cualquier cambio; detente si no es el autorizado.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
