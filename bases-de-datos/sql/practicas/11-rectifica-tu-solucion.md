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

## Diagnóstico de la regla y repetición breve

La vista conserva consulta, no reemplaza datos; mismo filtro en tabla/vista. EXPLAIN QUERY PLAN muestra acceso elegido, no mejora garantizada.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TABLE talleres(id INTEGER,sala TEXT);
INSERT INTO talleres VALUES(1,'Sur'),(2,'Norte'),(3,'Sur'),(4,'Este'),(5,'Sur');
CREATE VIEW agenda AS SELECT id,sala FROM talleres;
SELECT id FROM agenda WHERE sala='Este' ORDER BY id;
SELECT id FROM agenda WHERE sala='Sur' ORDER BY id;
SELECT id FROM talleres WHERE sala='Sur' ORDER BY id;
EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Sur';
CREATE INDEX ix_sala ON talleres(sala);
EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Sur';
SELECT id FROM agenda WHERE sala='Sur' ORDER BY id;
~~~

Este devuelve 4. Tabla y vista devuelven 1,3,5 para Sur. Para comparar planes lee detalle de ambos, SCAN indica escaneo y SEARCH búsqueda; el resultado posterior debe seguir igual. Si se usa un motor distinto no atribuyas sus planes a SQLite.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
