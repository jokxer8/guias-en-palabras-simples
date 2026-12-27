# 08 · Rectifica tu solución

[← Volver al capítulo](../capitulos/08-detecta-duplicados-sin-eliminar.md) · [Pistas](08-pistas.md)

~~~vb
Option Explicit
Sub RevisarMatriculas()
    Dim hoja As Worksheet
    Dim codigos As Range
    Dim celda As Range
    Dim codigo As String
    Set hoja = ThisWorkbook.Worksheets("Matriculas")
    Set codigos = hoja.Range("A2:A7")
    For Each celda In codigos
        codigo = CStr(celda.Value)
        If Len(Trim(codigo)) = 0 Then
            celda.Offset(0, 1).Value = "Falta dato"
        ElseIf Application.WorksheetFunction.CountIf(codigos, codigo) > 1 Then
            celda.Offset(0, 1).Value = "Consultar"
        Else
            celda.Offset(0, 1).Value = "Valido"
        End If
    Next
End Sub
~~~
Espera cuatro Consultar, un Valido y un Falta dato. Después de cambiar A4 a M44, quedan dos Consultar, tres Valido y un Falta dato. A2:A7 conserva exactamente los seis lugares; los únicos cambios de la macro están en B.

**Comprobación:** revisión documental con fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.


## Rectificación de los tres retos 3.0

A1 dos candidatos; B2 único; vacío separado. M1 y M2 repetidos; M3 único. A7 y a7 son candidatos a duplicado porque CountIf no distingue mayúsculas y minúsculas; B8 es único y el vacío se registra aparte. Conserva la columna original. Trim solo detecta el vacío, no normaliza la comparación.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/08-detecta-duplicados-sin-eliminar.md)
