# 03 · Celdas, rangos y nombres · Rectifica tu solución

[← Capítulo](../capitulos/03-celdas-rangos-y-nombres.md) · [Pistas](./03-pistas.md)

En un Sub nuevo, declara `hoja As Worksheet`, `primera As Long` y `segunda As Long` con Dim. Establece hoja mediante Set como en el capítulo. Escribe `primera = CLng(hoja.Range("SegundaLista").Value)`, `segunda = CLng(hoja.Cells(2, 2).Value)` y muestra `MsgBox "Total: " & CStr(primera + segunda)`. Cierra el Sub. Espera 12 y luego 14. Seleccionar otra hoja no cambia el origen.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.


## Rectificación de los tres retos 3.0

Suma 8 o 12. Range Inicio apunta a B1; Cells(2,2) lee B2. A1 permanece 1; cambia solo resultado de B1. Califica las referencias de hoja correctamente.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/03-celdas-rangos-y-nombres.md)
