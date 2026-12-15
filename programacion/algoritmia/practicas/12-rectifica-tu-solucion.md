# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md)

## A4 · Inventario con IDs repetidos

Copia [2,4,7,7,9]. Con `bisect_right` menos `bisect_left`, para 7 sale 4−2=2, para 5 sale 2−2=0, para 2 sale 1−0=1 y en vacío sale 0. La lista original sigue [7,2,7,9,4].

## A5 · ¿Preparar o recorrer?

Una búsqueda lineal examina hasta ocho elementos por consulta. La binaria examina hasta cuatro si ya están ordenados, pero preparar la copia cuesta trabajo. Para 100 consultas sobre datos estables, preparar una vez puede reducir comparaciones; no es una medición de tiempo.
