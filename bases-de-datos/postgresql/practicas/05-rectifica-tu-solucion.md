# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-altas-y-cambios-con-returning.md) · [Volver a las pistas](./05-pistas.md)

Usa `WHERE id = 9 RETURNING id, ubicacion` dentro de la transacción. No retorna filas; el ID 1 sigue en estante A.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** INSERT INTO entregas_practica(articulo,ubicacion) VALUES (...) RETURNING id,ubicacion devuelve dos filas.
- **Intermedia:** Identifica ID de Regla devuelto, BEGIN UPDATE con RETURNING, ROLLBACK vuelve C.
- **Difícil:** ID inexistente devuelve cero filas; comprueba existencia y estado final.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
