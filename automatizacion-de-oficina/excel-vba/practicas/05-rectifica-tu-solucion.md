# 05 · Rectifica tu solución

[← Volver al capítulo](../capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md) · [Pistas](05-pistas.md)

~~~vb
Option Explicit
Sub ContarEntregas()
    Dim hoja As Worksheet
    Dim ultima As Long
    Dim i As Long
    Dim total As Long
    Set hoja = ThisWorkbook.Worksheets("Entregas")
    If IsEmpty(hoja.Cells(hoja.Rows.Count, 1).Value) Then
        ultima = hoja.Cells(hoja.Rows.Count, 1).End(xlUp).Row
    Else
        ultima = hoja.Rows.Count
    End If
    For i = 2 To ultima
        If Not IsEmpty(hoja.Cells(i, 1).Value) Then
            total = total + 1
        End If
    Next i
    MsgBox "Entregas: " & CStr(total)
End Sub
~~~
La variable Long comienza en cero al entrar al Sub. Espera Entregas: 3, luego 4 al agregar E04 y 0 si quitas los datos de prueba dejando el encabezado.

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.
