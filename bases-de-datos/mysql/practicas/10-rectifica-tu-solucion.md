# 10 · Rectifica tu solución

[Volver al capítulo](../capitulos/10-diagnostica-una-base-local.md)

`CREATE TABLE salones (capacidad INT);` y `SHOW TABLES;` muestran ambas tablas; `SHOW COLUMNS FROM salones;` muestra `capacidad`.

Revisión documental con el manual oficial de MySQL 8.4. Ejecución pendiente.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT DATABASE() debe mostrar aula_revision; SHOW TABLES muestra materiales,salas.
- **Intermedia:** SHOW COLUMNS FROM salas indica capacidad INT, además de id.
- **Difícil:** Primero contexto, luego lista; ausencia puede ser objeto inexistente o falta de acceso; confirma con propietario y no ajustes producción.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

DATABASE(), SHOW TABLES, SHOW COLUMNS FROM; identificar base antes de diagnosticar columna. No crear ni conceder permisos para esconder problema.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Solo tras confirmar base aula_revision nueva y autorizada, prepara las dos tablas del enunciado.
SELECT DATABASE();
SHOW TABLES;
SHOW COLUMNS FROM salas;
-- Ficha A: aula_revision y solo materiales -> salas no visible; confirma existencia y permisos.
-- Ficha B: otra_revision -> contexto equivocado, detente y abre sesión autorizada.
~~~
