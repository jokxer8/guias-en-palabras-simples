# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-relaciona-tablas-sin-perder-filas.md) · [Pistas](./06-pistas.md)

En el segundo SELECT, cambia ON a `ON s.equipo_id = e.id AND s.estado = 'abierta'`. El resultado es Aula/1, Biblioteca/0, Lab/0.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** INNER JOIN devuelve solicitudes 10,11,13 del Aula, 12 de Biblioteca y 14 de Patio.
- **Intermedia:** LEFT JOIN con estado en ON, COUNT(s.id): Aula 2, Biblioteca 0, Lab 0, Patio 0.
- **Difícil:** Todos: Aula 3, Biblioteca 1, Lab 0, Patio 1; suma 5. COUNT(*) contaría 1 para Lab.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

LEFT JOIN conserva C si filtro está en ON; COUNT(s.id) ignora fila sintética NULL, COUNT(*) no. Cero abiertas de B no significa sin solicitudes.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE equipos(id INTEGER PRIMARY KEY,nombre TEXT);
CREATE TEMP TABLE solicitudes(id INTEGER PRIMARY KEY,equipo_id INTEGER,estado TEXT);
INSERT INTO equipos VALUES(1,'Aula'),(2,'Biblioteca'),(3,'Lab'),(4,'Patio');
INSERT INTO solicitudes VALUES(10,1,'abierta'),(11,1,'cerrada'),(12,2,'cerrada'),(13,1,'abierta'),(14,4,'cerrada');
SELECT e.nombre,s.id FROM equipos e INNER JOIN solicitudes s ON s.equipo_id=e.id ORDER BY e.id,s.id;
SELECT e.nombre,COUNT(s.id) FROM equipos e LEFT JOIN solicitudes s ON s.equipo_id=e.id AND s.estado='abierta' GROUP BY e.id,e.nombre ORDER BY e.id;
SELECT e.nombre,COUNT(*) AS filas_union,COUNT(s.id) AS solicitudes FROM equipos e LEFT JOIN solicitudes s ON s.equipo_id=e.id GROUP BY e.id,e.nombre ORDER BY e.id;
~~~

Primero cinco solicitudes coincidentes (10,11,13,12,14). Abiertas por equipo: Aula2, Biblioteca0, Lab0, Patio0. En última consulta Lab muestra filas_union 1 pero solicitudes 0; total de solicitudes reales 5. Filtro de abiertas debe estar en ON, porque WHERE descarta las filas sin pareja.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
