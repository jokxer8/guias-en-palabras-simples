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
