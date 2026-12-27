# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-agrupa-y-filtra-grupos.md) · [Volver a las pistas](./04-pistas.md)

Reemplaza HAVING por `HAVING COUNT(minutos) >= 2`. Solo queda Este.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** Este 2, Norte 2, Sur 3 mediante WHERE estado='hecha' y GROUP BY sala.
- **Intermedia:** Este 30/2 y Sur 40/2 con HAVING COUNT(minutos)>=2.
- **Difícil:** Sur tiene 3 filas y 2 mediciones, Norte 2 y 1; no se deben rellenar NULL con cero sin criterio.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

WHERE limita filas antes de agrupar; HAVING limita grupos, COUNT(minutos) ignora NULL. Un registro de 0 cuenta como medición.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE revisiones(sala TEXT,minutos INTEGER,estado TEXT);
INSERT INTO revisiones VALUES ('Este',12,'hecha'),('Este',18,'hecha'),('Este',99,'pendiente'),('Norte',10,'hecha'),('Norte',NULL,'hecha'),('Sur',25,'hecha'),('Sur',15,'hecha'),('Sur',NULL,'hecha');
SELECT sala,COUNT(*) FROM revisiones WHERE estado='hecha' GROUP BY sala ORDER BY sala;
SELECT sala,SUM(minutos),COUNT(minutos) FROM revisiones WHERE estado='hecha' GROUP BY sala HAVING COUNT(minutos)>=2 ORDER BY sala;
SELECT sala,COUNT(*),COUNT(minutos) FROM revisiones WHERE estado='hecha' GROUP BY sala ORDER BY sala;
~~~

Este/Norte/Sur cuentan 2,2,3 filas hechas. El segundo resultado Este30/2 y Sur40/2; Norte tiene una medición. Si incluyes fila de 99 pendiente, total de Este cambia indebidamente. Si usas COUNT(*) como mediciones, Sur presenta 3 en vez de 2.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
