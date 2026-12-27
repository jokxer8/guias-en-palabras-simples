# 07 · Rectifica tu solución

[← Volver al capítulo](../capitulos/07-funciones-byval-byref-y-recursion.md) · [Pistas](07-pistas.md)

~~~vb
Option Strict On
Option Explicit On
Option Infer On
Module Program
    Function Tarjetas(ByVal sobres As Integer, ByVal porSobre As Integer) As Integer
        Return sobres * porSobre
    End Function
    Sub Entregar(ByRef sobres As Integer)
        If sobres > 0 Then
            sobres = sobres - 1
        End If
    End Sub
    Function Sumar(ByVal n As Integer) As Integer
        If n <= 0 Then
            Return 0
        End If
        Return n + Sumar(n - 1)
    End Function
    Sub Main()
        Dim sobres As Integer = 5
        System.Console.WriteLine(Tarjetas(sobres, 2))
        Entregar(sobres)
        System.Console.WriteLine(sobres)
        System.Console.WriteLine(Sumar(sobres))
    End Sub
End Module
~~~
Espera 10, 4 y 10. Con sobres = 0 espera 0, 0 y 0. No cambies la condición final para probar cantidades grandes.

**Comprobación:** revisión documental con fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.
