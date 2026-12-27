# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-pregunta-si-existe-una-fila.md) · [Pistas](./07-pistas.md)

Deja solo `WHERE s.equipo_id = e.id` dentro de `NOT EXISTS`. Debe salir Lab, ya que Biblioteca conserva la solicitud 12.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** EXISTS con estado='cerrada': Aula,Biblioteca,Lab.
- **Intermedia:** NOT EXISTS con estado='abierta': Biblioteca,Lab.
- **Difícil:** Dos EXISTS con estados distintos: Aula. Lab no tiene abierta pero sí cerrada.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Usa subconsulta correlacionada por equipo y condición de estado. NOT EXISTS abierta incluye B y C; NOT EXISTS sin estado solo C.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE equipos(id INTEGER PRIMARY KEY,nombre TEXT);
CREATE TEMP TABLE solicitudes(id INTEGER PRIMARY KEY,equipo_id INTEGER,estado TEXT);
INSERT INTO equipos VALUES(1,'Aula'),(2,'Biblioteca'),(3,'Lab');
INSERT INTO solicitudes VALUES(10,1,'abierta'),(11,1,'cerrada'),(12,2,'cerrada'),(13,3,'cerrada');
SELECT e.nombre FROM equipos e WHERE EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='cerrada') ORDER BY e.id;
SELECT e.nombre FROM equipos e WHERE NOT EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='abierta') ORDER BY e.id;
SELECT e.nombre FROM equipos e WHERE EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='abierta') AND EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado='cerrada') ORDER BY e.id;
~~~

Con cerradas: los tres. Sin abiertas: Biblioteca y Lab. Con ambas: Aula. La subconsulta se relaciona con el equipo concreto en cada fila. Si olvidas s.equipo_id=e.id, una única solicitud abierta sirve erróneamente para todos los equipos.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
