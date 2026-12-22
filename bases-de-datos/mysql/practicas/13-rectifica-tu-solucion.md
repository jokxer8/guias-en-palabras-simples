# 13 · Rectifica tu solución

[← Capítulo](../capitulos/13-practica-facil-organiza-el-catalogo.md) · [Pistas](13-pistas.md)

Tras añadir los registros, `SELECT id,nombre,precio FROM productos WHERE existencia>0 AND precio<=65.00 ORDER BY precio,id;` debe mostrar 4/Agua/40.00, 1/Té/65.00, 3/Jugo/65.00. Repite el filtro con `COUNT(*)`: deben salir 3. Chocolate supera el límite, Café no tiene existencia. No interpretes la revisión documental como prueba ejecutada.

Vuelve al capítulo y compara tu predicción. Explica qué cambió sin limitarte a copiar la consulta.
