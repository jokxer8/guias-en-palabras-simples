# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-combina-conjuntos.md) · [Volver a las pistas](./05-pistas.md)

`SELECT codigo FROM tarde EXCEPT SELECT codigo FROM manana ORDER BY codigo;` → D4.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** INTERSECT devuelve B2,C3,D4.
- **Intermedia:** EXCEPT mañana menos tarde devuelve A1; UNION ALL tiene 8 apariciones.
- **Difícil:** Tarde menos mañana no devuelve códigos; la intersección conserva los mismos tres en ambos sentidos.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

INTERSECT devuelve Y; A EXCEPT B devuelve X y B EXCEPT A devuelve Z; UNION ALL conserva seis menciones. UNION elimina repetidos.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE manana(codigo TEXT);
CREATE TEMP TABLE tarde(codigo TEXT);
INSERT INTO manana VALUES ('A1'),('A1'),('B2'),('C3'),('D4');
INSERT INTO tarde VALUES ('B2'),('D4'),('C3');
SELECT codigo FROM manana INTERSECT SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM manana EXCEPT SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM manana UNION ALL SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM tarde EXCEPT SELECT codigo FROM manana ORDER BY codigo;
SELECT codigo FROM tarde INTERSECT SELECT codigo FROM manana ORDER BY codigo;
~~~

Las listas compartidas son B2,C3,D4 en ambos sentidos. A1 exclusivo de mañana (aunque aparece dos veces allí). Tarde menos mañana vacío. UNION ALL conserva ocho escaneos. Si usas UNION obtienes cuatro códigos distintos, no ocho escaneos: cada operador responde una pregunta diferente.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
