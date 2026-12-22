# 13 · Pistas

[← Capítulo](../capitulos/13-practica-facil-lista-prestamos.md)

Elige las columnas necesarias y utiliza el estado como filtro. Ordenar una segunda columna solo desempata cuando coincide la primera. Cuenta todos los registros del grupo, no solo los que estás mostrando.

Intenta escribir primero tu decisión y el resultado esperado. [Rectifica tu solución](13-rectifica-tu-solucion.md).

## Repaso de toda la ruta

S1: NULL indica dato ausente; usa IS NULL en lugar de = NULL. S2: UNION conserva valores distintos, LEFT JOIN conserva filas de la izquierda; EXISTS contesta si hay coincidencias. S3: comprueba antes y después de ROLLBACK; ROW_NUMBER permite ordenar candidatos. S4: una vista representa una consulta y un índice puede acelerar el filtro; no concedas escritura.
