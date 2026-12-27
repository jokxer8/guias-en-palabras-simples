# 08 · Rectifica tu solución

[← Volver al capítulo](../capitulos/08-clases-y-encapsulacion.md) · [Pistas](08-pistas.md)

~~~vb
Option Strict On
Option Explicit On
Option Infer On
Class Casillero
    Private cantidad As Integer = 0
    Public ReadOnly Property Ocupados As Integer
        Get
            Return cantidad
        End Get
    End Property
    Public Function Ocupar(ByVal unidades As Integer) As Boolean
        If unidades <= 0 OrElse unidades > 6 - cantidad Then
            Return False
        End If
        cantidad = cantidad + unidades
        Return True
    End Function
End Class
Module Program
    Sub Main()
        Dim a As New Casillero()
        Dim b As New Casillero()
        System.Console.WriteLine(a.Ocupar(4))
        System.Console.WriteLine(a.Ocupar(3))
        System.Console.WriteLine(a.Ocupar(0))
        System.Console.WriteLine(b.Ocupar(1))
        System.Console.WriteLine(a.Ocupados)
        System.Console.WriteLine(b.Ocupados)
    End Sub
End Module
~~~
Espera True, False, False, True, 4 y 1. Cambia 3 por 2: a termina lleno (6), b sigue en 1.

**Comprobación:** revisión documental con fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.
