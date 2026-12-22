# 13 · Rectifica tu solución

[← Capítulo](../capitulos/13-practica-facil-lista-prestamos.md) · [Pistas](13-pistas.md)

Tras añadir ambas filas con INSERT, consulta con SELECT id FROM prestamos WHERE estado='abierto' ORDER BY fecha,id; y luego con cerrado. Abierto: 3,4,1; cerrado: 2,5. El resumen por estado devuelve abierto/3 y cerrado/2. Una lista de tres IDs sin orden correcto no supera la prueba.

Vuelve al capítulo y compara tu predicción. Explica qué cambió sin limitarte a copiar la consulta.

## Repaso de toda la ruta

S1: abierto/3 y cerrado/2 en el conjunto ampliado; NULL no es 0 ni una cadena vacía. S2: UNION para la lista sin repeticiones, LEFT JOIN desde lectores hacia préstamos y EXISTS para un sí/no por lector; Ana debe seguir visible en LEFT JOIN. S3: la fila agregada fuera de la transacción permanece, pero la modificación ensayada dentro vuelve al valor original tras ROLLBACK; ordenar por fecha e identificador da prioridad explícita, sin borrar candidatos. S4: vista con WHERE estado='abierto', índice por estado si beneficia al plan; enlaza estado como parámetro, no concatenes; en un motor con roles usa SELECT sobre el objeto necesario, no permisos de modificación. Estas propuestas se comprueban con los capítulos citados; no son nuevas ejecuciones.
