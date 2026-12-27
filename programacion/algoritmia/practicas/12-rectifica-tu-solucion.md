# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md)

## A4 · Inventario con IDs repetidos

Copia [2,4,7,7,9]. Recorre esa copia contando coincidencias (no detengas la búsqueda en la primera). Para 7: acumulados 0,0,1,2,2; para 5: 0 en las cinco visitas; para 2: 1,1,1,1,1. En vacío, cero vueltas y cero coincidencias. La lista original sigue [7,2,7,9,4]. Si devuelves solo 1 para 7, confundiste contar con encontrar.

Profundización opcional: la posición de inserción izquierda (capítulo 10) señala el primer lugar donde cabría el valor; un límite derecho, inmediatamente después de sus iguales, permite restar ambos índices. En Python estos límites se obtienen con bisect_left y bisect_right respectivamente, pero no son necesarios en papel.

## A5 · ¿Preparar o recorrer?

Una búsqueda lineal examina hasta ocho elementos por consulta. La binaria examina hasta cuatro si ya están ordenados, pero preparar la copia cuesta trabajo. Para 100 consultas sobre datos estables, preparar una vez puede reducir comparaciones; no es una medición de tiempo.
