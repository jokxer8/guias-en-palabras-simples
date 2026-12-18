# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-filtra-objetos-y-exporta-csv.md)

Usa `Where-Object { $_.Cantidad -le 5 }` y añade `$releidos.Nombre` al final. Verifica `Filas: 2`; la lista de nombres debe mostrar Papel y Tijeras, en ese orden. Lápices no se exporta.
