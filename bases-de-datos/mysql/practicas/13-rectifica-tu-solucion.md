# 13 · Rectifica tu solución

[← Capítulo](../capitulos/13-practica-facil-organiza-el-catalogo.md) · [Pistas](13-pistas.md)

Tras añadir los registros, `SELECT id,nombre,precio FROM productos WHERE existencia>0 AND precio<=65.00 ORDER BY precio,id;` debe mostrar 4/Agua/40.00, 1/Té/65.00, 3/Jugo/65.00. Repite el filtro con `COUNT(*)`: deben salir 3. Chocolate supera el límite, Café no tiene existencia. No interpretes la revisión documental como prueba ejecutada.

Vuelve al capítulo y compara tu predicción. Explica qué cambió sin limitarte a copiar la consulta.

## Repaso de toda la ruta

M1: ejecuta SELECT DATABASE() en una sesión de ensayo, utiliza DECIMAL(8,2) para precio, VARCHAR para nombre, INT para existencia y NULL para un dato desconocido; ordena por precio, id y usa LIMIT solo si necesitas paginar. M2: clientes(id,nombre), pedidos(id,cliente_id,total); corrige por id dentro de una transacción de laboratorio, verifica y revierte; LEFT JOIN desde clientes conserva al que no tiene pedidos. M3: TRIM limpia espacios, considera zona original y destino explícitos; JSON_EXTRACT selecciona un campo, una vista representa una consulta y un índice facilita búsquedas. M4: SHOW TABLES y SHOW COLUMNS identifican objetos; recupera el respaldo en una base aislada y compara datos; permite SELECT sobre catálogo únicamente y verifica identidad del servidor con su CA; confirma que consultar otra tabla está denegado. Los retos conceptuales no implican ejecución ni acceso real.
