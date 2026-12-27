# 14 · Rectifica tu solución

[← Capítulo](../capitulos/14-practica-intermedia-informes-multi-tabla.md) · [Pistas](14-pistas.md)

Después de preparar el caso de práctica como indica el capítulo, compara tus consultas con esta propuesta:

```sql
INSERT INTO lectores VALUES (4,'Noa');
INSERT INTO prestamos VALUES (14,1,'abierto'),(15,4,'cerrado');
SELECT l.id,l.nombre,COUNT(p.id) AS cerrados
FROM lectores AS l LEFT JOIN prestamos AS p
ON l.id=p.lector_id AND p.estado='cerrado'
GROUP BY l.id,l.nombre ORDER BY l.id;
SELECT l.id,COUNT(p.id) AS cantidad
FROM lectores AS l LEFT JOIN prestamos AS p ON l.id=p.lector_id
GROUP BY l.id HAVING COUNT(p.id)>=2 ORDER BY l.id;
SELECT COUNT(*) FROM prestamos WHERE estado='cerrado';
```

Ana/1, Luis/0, Eva/0, Noa/1; total cerrado 2. Solo Ana supera el umbral: ID 1/3. Si ambos ceros no están presentes, el informe aún no cumple.

Explica el resultado con tus palabras y guarda la evidencia. 


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** Ana 1,Luis 1,Eva 0,Noa 0 por LEFT JOIN con estado cerrado.
- **Intermedia:** Ana y Luis tienen 2 mediante GROUP BY HAVING COUNT(p.id)>=2.
- **Difícil:** Abiertos Ana 1,Luis 1,Eva 0,Noa 1; suma 3 igual COUNT directo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Filtro de estado va en ON para LEFT JOIN. COUNT de solicitud real y HAVING >=2. Un WHERE de estado suprime lectores sin coincidencias.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TABLE lectores(id INTEGER PRIMARY KEY,nombre TEXT);
CREATE TABLE prestamos(id INTEGER PRIMARY KEY,lector_id INTEGER,estado TEXT);
INSERT INTO lectores VALUES(1,'Ana'),(2,'Luis'),(3,'Eva'),(4,'Noa');
INSERT INTO prestamos VALUES(11,1,'abierto'),(12,1,'cerrado'),(13,2,'abierto'),(14,4,'abierto'),(15,2,'cerrado');
SELECT l.nombre,COUNT(p.id) FROM lectores l LEFT JOIN prestamos p ON l.id=p.lector_id AND p.estado='cerrado' GROUP BY l.id,l.nombre ORDER BY l.id;
SELECT l.nombre,COUNT(p.id) FROM lectores l LEFT JOIN prestamos p ON l.id=p.lector_id GROUP BY l.id,l.nombre HAVING COUNT(p.id)>=2 ORDER BY l.id;
SELECT l.nombre,COUNT(p.id) FROM lectores l LEFT JOIN prestamos p ON l.id=p.lector_id AND p.estado='abierto' GROUP BY l.id,l.nombre ORDER BY l.id;
SELECT COUNT(*) FROM prestamos WHERE estado='abierto';
~~~

Cerrados Ana1,Luis1,Eva0,Noa0. Dos o más: Ana2,Luis2. Abiertos Ana1,Luis1,Eva0,Noa1, suma3 confirmada con consulta directa. Si usas INNER o WHERE estado en lugar de ON, se pierde lector sin casos.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
