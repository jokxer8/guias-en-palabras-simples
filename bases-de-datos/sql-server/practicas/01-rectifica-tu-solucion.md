# Rectifica tu solución · Distingue la instancia y la base de datos

[Volver al capítulo](../capitulos/01-distingue-instancia-y-base.md) · [Pistas](01-pistas.md)

La versión debe coincidir si ambas ventanas apuntan a la misma instancia y no se ha actualizado entre consultas. La coincidencia por sí sola no prueba que sea la misma instancia. DB_NAME() cambia con la base activa. Si no tienes una segunda base, anota el nombre observado sin crear una en el servidor real.

Si no coincide, vuelve al ejemplo inicial y verifica el contexto antes de repetir el cambio.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT SERVERPROPERTY('ProductVersion'), DB_NAME(); son datos del motor, no de SSMS.
- **Intermedia:** Mantiene versión y cambia base A/B si misma instancia; lectura si no hay entorno.
- **Difícil:** No ejecutar DDL ni DML en master; tampoco en taller_lab de EXTERNO. La misma versión y nombre de base no prueban la instancia. Contrasta el servidor de conexión con LAB; SERVERPROPERTY('ServerName') puede aportar información adicional sin sustituir el control del entorno autorizado.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

SERVERPROPERTY ProductVersion versión de instancia, DB_NAME base activa; apertura de cliente no garantiza contexto.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
SELECT SERVERPROPERTY('ProductVersion') AS version_instancia, DB_NAME() AS base_actual;
-- Ficha A taller_lab y B inventario_lab: misma versión, base distinta.
-- Si base_actual es master o cualquier base ajena, detente.
~~~
