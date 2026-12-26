# 05 · Rectifica tu solución

[← Volver al capítulo](../capitulos/05-fechas-listas-arreglos-y-enumeraciones.md) · [Pistas](05-pistas.md)

Una solución completa para Program.vb:

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Enum EstadoSala
        Disponible
        Ocupada
    End Enum
    Sub Main()
        Dim fecha As Date = New Date(2027, 2, 12)
        Dim turnos() As Integer = {25, 45}
        Dim grupos As New System.Collections.Generic.List(Of String)
        grupos.Add("A")
        grupos.Add("B")
        grupos.Add("C")
        Dim estado As EstadoSala = EstadoSala.Ocupada
        System.Console.WriteLine(fecha.AddDays(1).Day)
        System.Console.WriteLine(turnos(1))
        System.Console.WriteLine(grupos.Count)
        If estado = EstadoSala.Ocupada Then
            System.Console.WriteLine("Ocupada")
        End If
    End Sub
End Module
~~~

Compara 13, 45, 3 y Ocupada. Al cambiar a Disponible, solo deben quedar las tres primeras líneas.

**Comprobación:** revisión documental con las fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.
