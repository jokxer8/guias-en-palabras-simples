# 03 · Celdas, rangos y nombres · Rectifica tu solución

[← Capítulo](../capitulos/03-celdas-rangos-y-nombres.md) · [Pistas](./03-pistas.md)

En un Sub nuevo, declara `hoja As Worksheet`, `primera As Long` y `segunda As Long` con Dim. Establece hoja mediante Set como en el capítulo. Escribe `primera = CLng(hoja.Range("SegundaLista").Value)`, `segunda = CLng(hoja.Cells(2, 2).Value)` y muestra `MsgBox "Total: " & CStr(primera + segunda)`. Cierra el Sub. Espera 12 y luego 14. Seleccionar otra hoja no cambia el origen.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.
