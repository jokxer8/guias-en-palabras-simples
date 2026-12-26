# 06 · Rectifica tu solución

[← Volver al capítulo](../capitulos/06-bucles-y-diccionarios.md) · [Pistas](06-pistas.md)

~~~vb
Option Strict On
Option Explicit On
Option Infer On
Module Program
    Sub Main()
        Dim cupos As New System.Collections.Generic.Dictionary(Of String, Integer)
        cupos.Add("A1", 8)
        cupos.Add("A2", 0)
        cupos.Add("A3", 3)
        Dim total As Integer = 0
        For Each cantidad As Integer In cupos.Values
            total = total + cantidad
        Next
        System.Console.WriteLine("Total: " & CStr(total))
        Dim consultas() As String = {"A2", "A9"}
        For i As Integer = 0 To consultas.Length - 1
            Dim valor As Integer = 0
            If cupos.TryGetValue(consultas(i), valor) Then
                System.Console.WriteLine(CStr(valor))
            Else
                System.Console.WriteLine("No existe")
            End If
        Next
    End Sub
End Module
~~~
Espera 11, 0 y No existe. Agregar A4 con 4 antes del bucle produce 15 sin cambiar las consultas.

**Comprobación:** revisión documental con las fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.
