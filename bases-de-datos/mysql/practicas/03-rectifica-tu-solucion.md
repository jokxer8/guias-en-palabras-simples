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

## Diagnóstico de la regla y repetición breve

LIKE 'Té%' restringe patrón, ORDER BY precio,id resuelve empates. LIMIT/OFFSET después del filtro; repetir datos distintos entre páginas no es instantánea estable.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Prepara menu_paginas con colación ai_ci según ejemplo.
INSERT INTO menu_paginas VALUES(5,'Té blanco',105.00);
SELECT id,`order`,precio FROM menu_paginas WHERE `order` LIKE 'te%' ORDER BY precio,id LIMIT 2 OFFSET 0;
SELECT id,`order`,precio FROM menu_paginas WHERE `order` LIKE 'te%' ORDER BY precio,id LIMIT 2 OFFSET 2;
SELECT id,`order`,precio FROM menu_paginas WHERE `order` LIKE 'te%' AND precio<=105.00 ORDER BY precio,id;
~~~
