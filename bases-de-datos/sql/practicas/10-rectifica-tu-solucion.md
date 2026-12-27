# 10 · Rectifica tu solución

[Volver al capítulo](../capitulos/10-ordena-y-detecta-duplicados.md)

Cambia `id DESC` dentro de `OVER` por `id ASC`. Espera 1/A y 3/B.

Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** CTE ROW_NUMBER con DESC y WHERE n=1: 4 B,5 C,6 A.
- **Intermedia:** ASC y n=1: 1 A,3 B,5 C.
- **Difícil:** DESC con n>1: 1 A,2 A,3 B; SELECT completo sigue con 6 filas; no DELETE.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

PARTITION BY reinicia el número por código; ORDER BY id DESC elige mayor. No uses DISTINCT para perder evidencia de filas originales.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TABLE envios(id INTEGER,codigo TEXT);
INSERT INTO envios VALUES(1,'A'),(2,'A'),(3,'B'),(4,'B'),(5,'C'),(6,'A');
WITH orden AS (SELECT id,codigo,ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY id DESC) n FROM envios)
SELECT id,codigo FROM orden WHERE n=1 ORDER BY id;
WITH orden AS (SELECT id,codigo,ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY id ASC) n FROM envios)
SELECT id,codigo FROM orden WHERE n=1 ORDER BY id;
SELECT id,codigo,ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY id DESC) n FROM envios ORDER BY codigo,n;
SELECT COUNT(*) FROM envios;
~~~

DESC selecciona 4 B,5 C,6 A; ASC 1 A,3 B,5 C. Descartados del informe de últimas son 1 A,2 A,3 B; siguen presentes en las seis filas originales. DISTINCT no identifica cuál ocurrencia se priorizó.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
