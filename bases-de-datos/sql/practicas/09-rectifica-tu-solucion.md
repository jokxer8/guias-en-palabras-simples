# 09 · Rectifica tu solución

Después de intentar la práctica, compara tu decisión y sus resultados.

~~~sql
BEGIN;
UPDATE prestamos SET estado = 'revisar' WHERE id = 2;
SELECT id, estado FROM prestamos ORDER BY id;
ROLLBACK;
SELECT id, estado FROM prestamos ORDER BY id;
~~~

**Comprueba:** Dentro: `1 | pendiente` y `2 | revisar`. Fuera: `1 | pendiente` y `2 | devuelto`.

[Volver al capítulo](../capitulos/09-edita-y-revierte-en-una-transaccion.md) · [Pistas](09-pistas.md)


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** BEGIN; UPDATE prestamos SET estado='revisar' WHERE id=2; SELECT * FROM prestamos; ROLLBACK; vuelve devuelto.
- **Intermedia:** BEGIN; DELETE FROM prestamos WHERE id=1; SELECT * FROM prestamos; ROLLBACK; vuelve pendiente y devuelto.
- **Difícil:** WHERE id=99 no cambia datos; comprueba selección previa, ejecuta cambio del 1 y revierte, confirma ambos originales.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
