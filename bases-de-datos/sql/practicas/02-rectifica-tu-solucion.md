# 02 · Rectifica tu solución: Nombra columnas y entiende los tipos y NULL

[Vuelve al capítulo](../capitulos/02-nombra-columnas-tipos-y-null.md)

Después de ejecutar la preparación del capítulo, usa:

```sql
SELECT codigo FROM inventario WHERE revisiones = 0;
SELECT codigo FROM inventario WHERE revisiones = NULL;
```

La primera consulta devuelve `007`. La segunda no devuelve filas, porque la comparación con `NULL` no da verdadero.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** `WHERE revisiones=0 ORDER BY codigo` devuelve 007,009.
- **Intermedia:** `IS NULL` devuelve 011,042; `IS NOT NULL` devuelve 007,009,105.
- **Difícil:** `= NULL` no da verdadero; 2+3=5 y los códigos siguen siendo texto.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

IS NULL detecta ausencia; = 0 detecta cero. No uses = NULL; 1 ausente + 2 presentes = 3. Mantén el código entre comillas.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. Los dos SELECT COUNT(*) finales son una comprobación opcional del material de respuesta: se enseñarán en el capítulo 04. Para resolver hoy basta contar a mano las filas de los dos listados (2 + 3 = 5). No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE inventario(codigo TEXT,revisiones INTEGER);
INSERT INTO inventario VALUES ('007',0),('042',NULL),('105',2),('009',0),('011',NULL);
SELECT codigo FROM inventario WHERE revisiones=0 ORDER BY codigo;
SELECT codigo FROM inventario WHERE revisiones IS NULL ORDER BY codigo;
SELECT codigo FROM inventario WHERE revisiones IS NOT NULL ORDER BY codigo;
SELECT codigo FROM inventario WHERE revisiones=NULL;
SELECT COUNT(*) FROM inventario WHERE revisiones IS NULL;
SELECT COUNT(*) FROM inventario WHERE revisiones IS NOT NULL;
~~~

Las tres listas son 007/009, 011/042 y 007/009/105 respectivamente. La comparación =NULL no devuelve fila; cuenta 2 ausencias y 3 presencias. Si el informe pierde el cero inicial, revisa tipo TEXT, no el filtro. Mantén NULL sin comillas.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
