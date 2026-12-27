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


## Rectificación de los tres retos 3.0

La calificación ThisWorkbook.Worksheets("Datos").Range("A1") hace estable el origen. La hoja activa no cambia lectura. No escribas ni guardes en segunda copia.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/06-hojas-libros-y-referencias-explicitas.md)
