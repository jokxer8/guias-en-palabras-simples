# 08 · Rectifica tu solución

Después de intentar la práctica, compara tu decisión y sus resultados.

~~~sql
INSERT INTO materiales (id, nombre, ubicacion)
VALUES (3, 'Linterna', 'Estante B');
SELECT nombre, ubicacion FROM materiales WHERE ubicacion IS NOT NULL;
~~~

**Comprueba:** Solo `Linterna | Estante B`.

[Volver al capítulo](../capitulos/08-crea-y-puebla-tablas-de-practica.md) · [Pistas](08-pistas.md)


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** CREATE TEMP TABLE herramientas(id INTEGER PRIMARY KEY,nombre TEXT NOT NULL); INSERT INTO herramientas VALUES(1,'Martillo'),(2,'Llave'); SELECT * FROM herramientas ORDER BY id.
- **Intermedia:** ALTER TABLE herramientas ADD COLUMN estante TEXT; INSERT INTO herramientas VALUES(3,'Lima','C'); WHERE estante IS NULL devuelve 1,2.
- **Difícil:** Un INSERT con id 1 repetido y otro con nombre NULL se rechazan; SELECT ordenado sigue mostrando las tres filas.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

PRIMARY KEY rechaza identidad repetida; NOT NULL rechaza ausencia de nombre. DEFAULT no equivale a NULL en campo opcional. No pruebes en tabla compartida.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE herramientas(id INTEGER PRIMARY KEY,nombre TEXT NOT NULL);
INSERT INTO herramientas(id,nombre) VALUES(1,'Martillo'),(2,'Llave');
SELECT id,nombre FROM herramientas ORDER BY id;
ALTER TABLE herramientas ADD COLUMN estante TEXT;
INSERT INTO herramientas(id,nombre,estante) VALUES(3,'Lima','C');
SELECT id FROM herramientas WHERE estante IS NULL ORDER BY id;
SELECT id,nombre,estante FROM herramientas ORDER BY id;
~~~

Primero filas 1 y2; después estante ausente en 1/2 y C para 3. En la copia de laboratorio ejecuta por separado INSERT INTO herramientas VALUES(1,'Duplicado','A'); y INSERT INTO herramientas VALUES(4,NULL,'A'); ambas se deben rechazar (clave y nombre obligatorio respectivamente). Después SELECT completo sigue dando tres filas. No uses OR REPLACE: escondería el rechazo esperado.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
