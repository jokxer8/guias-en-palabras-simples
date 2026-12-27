# 13 · Rectifica tu solución

[← Capítulo](../capitulos/13-practica-facil-lista-prestamos.md) · [Pistas](13-pistas.md)

Tras añadir ambas filas con INSERT, consulta con SELECT id FROM prestamos WHERE estado='abierto' ORDER BY fecha,id; y luego con cerrado. Abierto: 3,4,1; cerrado: 2,5. El resumen por estado devuelve abierto/3 y cerrado/2. Una lista de tres IDs sin orden correcto no supera la prueba.

Vuelve al capítulo y compara tu predicción. Explica qué cambió sin limitarte a copiar la consulta.

## Repaso de toda la ruta

S1: abierto/3 y cerrado/2 en el conjunto ampliado; NULL no es 0 ni una cadena vacía. S2: UNION para la lista sin repeticiones, LEFT JOIN desde lectores hacia préstamos y EXISTS para un sí/no por lector; Ana debe seguir visible en LEFT JOIN. S3: la fila agregada fuera de la transacción permanece, pero la modificación ensayada dentro vuelve al valor original tras ROLLBACK; ordenar por fecha e identificador da prioridad explícita, sin borrar candidatos. S4: vista con WHERE estado='abierto', índice por estado si beneficia al plan; enlaza estado como parámetro, no concatenes; en un motor con roles usa SELECT sobre el objeto necesario, no permisos de modificación. Estas propuestas se comprueban con los capítulos citados; no son nuevas ejecuciones.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** WHERE estado='abierto' ORDER BY fecha,id: 8,9,6.
- **Intermedia:** Abierto 3 cerrado 1; total 4.
- **Difícil:** Cerrado 7; los IDs de ambos informes no coinciden y sus conteos suman 4.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

ORDER BY fecha,id desambigua empate. Con estado pendiente, abiertos y cerrados no cubren todos; incluye tercer grupo en conciliación.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TABLE reservas(id INTEGER,estado TEXT,fecha TEXT);
INSERT INTO reservas VALUES(6,'abierto','2026-12-03'),(7,'cerrado','2026-12-01'),(8,'abierto','2026-12-01'),(9,'abierto','2026-12-01');
SELECT id FROM reservas WHERE estado='abierto' ORDER BY fecha,id;
SELECT estado,COUNT(*) FROM reservas GROUP BY estado ORDER BY estado;
SELECT COUNT(*) FROM reservas;
SELECT id FROM reservas WHERE estado='cerrado' ORDER BY fecha,id;
~~~

Abiertos 8,9,6; cerrado 7. Conteos abierto3 y cerrado1; total4. Si omites el desempate por ID, 8 y9 no tienen orden garantizado. Las dos categorías cubren este conjunto, no todo posible catálogo con estados adicionales.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
