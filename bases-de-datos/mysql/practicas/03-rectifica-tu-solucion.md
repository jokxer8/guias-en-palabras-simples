# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-consulta-ordena-y-pagina.md)

Ejecuta la consulta en la misma sesión del capítulo, con la tabla temporal ya cargada:

~~~sql
SELECT id, `order` AS bebida FROM menu_paginas WHERE `order` LIKE 'te%' ORDER BY precio, id LIMIT 1 OFFSET 1;
~~~

Resultado esperado: **ID 2, Té verde**.
