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
