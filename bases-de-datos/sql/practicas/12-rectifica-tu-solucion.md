# 12 · Rectifica tu solución

[← Capítulo](../capitulos/12-consulta-con-parametros-y-permisos-minimos.md) · [Pistas](12-pistas.md)

En sqlite3 ejecuta `.parameter set ?1 "'pendiente'"` y repite el SELECT. Resultado: ninguna fila. Un resultado vacío no es un fallo de sintaxis ni un registro con NULL.

Vuelve al capítulo y compara tu predicción. Explica qué cambió sin limitarte a copiar la consulta.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** El enlace de pendiente devuelve 4.
- **Intermedia:** Abierto devuelve 1,3,5; el inexistente no filas.
- **Difícil:** Enlace de dato separado de SQL; acceso de lectura al archivo y política de la aplicación protegen la escritura; SQLite no tiene GRANT por usuario.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Parámetro es valor, no identificador/SQL; devuelve vacío si no coincide. Protege acceso al archivo y al proceso, no solo consulta.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo completo de los tres retos

Ejecuta únicamente en una conexión aislada vacía, o sigue en papel. Los datos de abajo reconstruyen los del enunciado; los resultados y límites se explican después. No sustituyas tablas que ya existan.

<!-- prueba-modelo-31 -->
~~~sql
CREATE TABLE prestamos(id INTEGER,estado TEXT);
INSERT INTO prestamos VALUES(1,'abierto'),(2,'cerrado'),(3,'abierto'),(4,'pendiente'),(5,'abierto');
SELECT id FROM prestamos WHERE estado=?1 ORDER BY id;
~~~

En la consola de SQLite usa .parameter init y .parameter set ?1 "'pendiente'"; ejecuta la consulta SELECT (la preparación no se repite). Luego asigna 'abierto' y 'inexistente' al parámetro sin modificar la consulta. Resultados 4; 1,3,5; vacío. No concatenes texto en el SQL; el acceso de lectura del proceso y archivo se controla aparte. La API puede enlazar ?1 como valor; eso no comprueba configuración de consola.

**Evidencia 3.1:** el código del bloque marcado se extrae literalmente mediante [verificar_modelos_31.py](verificar_modelos_31.py); ejecutado con Python 3.12.16 y SQLite 3.55.0 en Linux, en conexiones en memoria. El capítulo 12 utiliza enlazado de API, no los comandos de consola. El resultado no certifica otros motores, otros casos, rendimiento ni aprendizaje.
