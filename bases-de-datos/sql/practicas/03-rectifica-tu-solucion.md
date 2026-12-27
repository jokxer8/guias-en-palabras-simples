# 03 · Rectifica tu solución: Ordena y filtra resultados

[Vuelve al capítulo](../capitulos/03-ordena-y-filtra-resultados.md)

Después de ejecutar la preparación del capítulo, usa:

```sql
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias <= 3
ORDER BY dias ASC, id DESC;
SELECT id FROM prestamos WHERE tema = 'cocina' AND dias BETWEEN 2 AND 5
ORDER BY dias, id;
```

La primera consulta devuelve `3, 1`. La segunda devuelve `1, 4`, incluidos los dos extremos.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** `WHERE tema='cocina' AND dias<=3 ORDER BY id`: 1,6.
- **Intermedia:** `WHERE tema IN ('cocina','huerto') AND dias BETWEEN 2 AND 5 ORDER BY dias,id DESC`: 3,1,6,7,4.
- **Difícil:** Urgentes 1,3,6 con dias<=3 y tema permitido; aparte 5 con IS NULL. El dato ausente no es urgente por sí mismo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

AND exige ambas condiciones, OR une alternativas y BETWEEN incluye extremos. NULL no satisface <=3. Ordena el empate de 3 por ID.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TEMP TABLE prestamos(id INTEGER PRIMARY KEY,tema TEXT,dias INTEGER);
INSERT INTO prestamos VALUES (3,'huerto',2),(1,'cocina',2),(4,'cocina',5),(2,'historia',1),(5,'huerto',NULL),(6,'cocina',3),(7,'huerto',5);
SELECT id FROM prestamos WHERE tema='cocina' AND dias<=3 ORDER BY id;
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias BETWEEN 2 AND 5 ORDER BY dias,id DESC;
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias<=3 ORDER BY dias,id;
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias IS NULL ORDER BY id;
~~~

La primera lista es 1,6; la segunda 3,1,6,7,4. La urgente 1,3,6 no incluye historia ni el 5 desconocido. Si sustituyes NULL por 0 el ID5 se mezcla; revisa ausencia antes de comparar plazo.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.

## Recuperación espaciada

Trabaja primero con los datos de repaso del capítulo. Después verifica tu solución.

<!-- prueba-repaso-32 -->
~~~sql
CREATE TEMP TABLE prestamos(id INTEGER PRIMARY KEY,tema TEXT,dias INTEGER);
INSERT INTO prestamos VALUES(8,'huerto',3),(9,'cocina',3),(10,'cocina',4),(11,'cocina',NULL),(12,'cocina',1);
SELECT id FROM prestamos WHERE tema='cocina' AND dias<=3 ORDER BY id;
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias BETWEEN 3 AND 4 ORDER BY dias ASC,id DESC;
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias<=3 ORDER BY id;
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias IS NULL ORDER BY id;
~~~

- 24 h: IDs 9 y 12. La igualdad con 3 omitiría 12; el 8 no pertenece a cocina. El 10 excede el límite y 11 está sin dato.
- 7 días: IDs 9,8,10, con el empate de día 3 en ID descendente. Los valores conocidos de ambos bordes son válidos.
- 30 días: urgentes 8,9,12; ausentes 11. El 10 está fuera de ambos listados. Cambiar el límite inclusivo por igualdad o sustituir NULL por cero altera indebidamente el informe.

La [contraprueba 3.2](verificar_modelos_31.py) ejecuta este bloque y una variante errónea para cada condición de borde; no mide aprendizaje.

[Vuelve al capítulo](../capitulos/03-ordena-y-filtra-resultados.md).
