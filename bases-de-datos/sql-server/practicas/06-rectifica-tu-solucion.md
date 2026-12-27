# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-combina-filas-y-resume-por-area.md) · [Pistas](./06-pistas.md)

Agrega `HAVING COUNT(t.id)=0` después de GROUP BY y antes de ORDER BY. Sale Archivo/0/Sin casos.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Soporte2,Operación1,Archivo0,Calidad1.
- **Intermedia:** CASE WHEN COUNT(t.id)=0 THEN N'Sin casos' ELSE N'Con casos' END; Archivo sin casos.
- **Difícil:** Total4, suma4; COUNT(*) en Archivo daría1 por fila izquierda sin pareja.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

LEFT JOIN conserva fila sin coincidencia; COUNT de columna anulable de ticket real ignora NULL. WHERE posterior puede borrar grupo B.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
DECLARE @areas TABLE(id int PRIMARY KEY,nombre nvarchar(30));
DECLARE @tickets TABLE(id int PRIMARY KEY,area_id int);
INSERT INTO @areas VALUES(1,N'Soporte'),(2,N'Operación'),(3,N'Archivo'),(4,N'Calidad');
INSERT INTO @tickets VALUES(10,1),(11,1),(12,2),(13,4);
SELECT a.nombre,COUNT(t.id) AS tickets FROM @areas a LEFT JOIN @tickets t ON t.area_id=a.id GROUP BY a.id,a.nombre ORDER BY a.id;
SELECT a.nombre,CASE WHEN COUNT(t.id)=0 THEN N'Sin casos' ELSE N'Con casos' END AS estado,COUNT(t.id) AS tickets FROM @areas a LEFT JOIN @tickets t ON t.area_id=a.id GROUP BY a.id,a.nombre ORDER BY a.id;
SELECT a.nombre,COUNT(*) AS filas_join,COUNT(t.id) AS tickets FROM @areas a LEFT JOIN @tickets t ON t.area_id=a.id GROUP BY a.id,a.nombre ORDER BY a.id;
SELECT COUNT(*) AS total FROM @tickets;
~~~
