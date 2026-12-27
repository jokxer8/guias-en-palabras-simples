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

## Diagnóstico de la regla y repetición breve

Lee antes de BEGIN, UPDATE WHERE id, comprueba durante y ejecuta ROLLBACK. Cero filas afectadas no prueba un cambio real.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE prestamos(id INTEGER PRIMARY KEY,estado TEXT NOT NULL);
INSERT INTO prestamos VALUES(1,'pendiente'),(2,'devuelto');
BEGIN;
UPDATE prestamos SET estado='revisar' WHERE id=2;
SELECT id,estado FROM prestamos ORDER BY id;
ROLLBACK;
SELECT id,estado FROM prestamos ORDER BY id;
BEGIN;
DELETE FROM prestamos WHERE id=1;
SELECT id,estado FROM prestamos ORDER BY id;
ROLLBACK;
SELECT id,estado FROM prestamos ORDER BY id;
BEGIN;
SELECT id FROM prestamos WHERE id=99;
UPDATE prestamos SET estado='revisar' WHERE id=99;
SELECT id,estado FROM prestamos ORDER BY id;
UPDATE prestamos SET estado='revisar' WHERE id=1;
SELECT id,estado FROM prestamos ORDER BY id;
ROLLBACK;
SELECT id,estado FROM prestamos ORDER BY id;
~~~

Observa 2/revisar, rollback 2/devuelto; al borrar 1 queda 2 y al revertir vuelven dos. ID99 no existe, conserva ambos; el cambio válido afecta únicamente 1 y se revierte. Para comprobar ausencia, SELECT previo es suficiente en sesión aislada. No ejecutes DELETE sin WHERE.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
