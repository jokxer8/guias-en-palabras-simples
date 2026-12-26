# 06 · Rectifica tu solución

[← Volver al capítulo](../capitulos/06-hojas-libros-y-referencias-explicitas.md) · [Pistas](06-pistas.md)

~~~vb
Option Explicit
Sub SaldoDePrueba()
    Dim libro As Workbook
    Dim ventas As Worksheet
    Dim devoluciones As Worksheet
    Dim saldo As Long
    Set libro = ThisWorkbook
    Set ventas = libro.Worksheets("Ventas")
    Set devoluciones = libro.Worksheets("Devoluciones")
    saldo = CLng(ventas.Range("A2").Value) - CLng(devoluciones.Range("A2").Value)
    MsgBox ventas.Name & ": " & CStr(ventas.Range("A2").Value) & vbCrLf & devoluciones.Name & ": " & CStr(devoluciones.Range("A2").Value) & vbCrLf & "Saldo: " & CStr(saldo)
End Sub
~~~
Predice Ventas: 12, Devoluciones: 3, Saldo: 9. Cambia las devoluciones de prueba a 12: saldo 0. La hoja seleccionada no debe intervenir.

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.
