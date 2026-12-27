# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-consulta-ordena-y-pagina.md)

Ejecuta la consulta en la misma sesión del capítulo, con la tabla temporal ya cargada:

~~~sql
SELECT id, `order` AS bebida FROM menu_paginas WHERE `order` LIKE 'te%' ORDER BY precio, id LIMIT 1 OFFSET 1;
~~~

Resultado esperado: **ID 2, Té verde**.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** LIKE 'te%' ORDER BY precio,id LIMIT 2: 1,2.
- **Intermedia:** Segunda página OFFSET 2: 5,3; sin IDs repetidos.
- **Difícil:** WHERE order LIKE 'te%' AND precio<=105 devuelve 1,2,5; escribe order entre acentos graves. Ordenar por precio,id desempata.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
