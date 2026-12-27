# 07 · Rectifica tu solución

[← Volver al capítulo](../capitulos/07-tablas-filtros-y-validacion.md) · [Pistas](07-pistas.md)

~~~vb
Option Explicit
Sub RevisarTaller()
    Dim hoja As Worksheet
    Dim tabla As ListObject
    Dim i As Long
    Dim visibles As Long
    Set hoja = ThisWorkbook.Worksheets("Inscripciones")
    Set tabla = hoja.ListObjects("Taller")
    tabla.Range.AutoFilter Field:=2, Criteria1:="Confirmado"
    For i = 1 To tabla.ListRows.Count
        If Not tabla.ListRows(i).Range.EntireRow.Hidden Then
            visibles = visibles + 1
        End If
    Next
    tabla.ListColumns("Cupos").DataBodyRange.Validation.Add Type:=xlValidateWholeNumber, AlertStyle:=xlValidAlertStop, Operator:=xlBetween, Formula1:="1", Formula2:="5"
    tabla.ListColumns("Cupos").DataBodyRange.Validation.ShowError = True
    MsgBox CStr(visibles) & " de " & CStr(tabla.ListRows.Count)
End Sub
~~~
Espera 2 de 4. Comprueba 0 y 5 mediante entrada manual, y al borrar el filtro verifica que vuelven cuatro filas.

**Comprobación:** revisión documental con fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.


## Rectificación de los tres retos 3.0

Primero 2 visibles, 3 totales; taller 2/4, 0 se rechaza y 5 acepta. Último cuenta visibles según datos, total 5 al limpiar; no garantiza contenido ante pegado.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/07-tablas-filtros-y-validacion.md)
