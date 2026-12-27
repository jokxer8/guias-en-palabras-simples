# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-clases-y-encapsulacion.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Primero true y 2, segundo false y sigue 2.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

False,True,True,False; primero 5, segundo 3. No aceptar cero ni exceder límite.

**Diagnóstico orientativo:** Una petición rechazada cambia cantidad: localiza asignación antes de validación y mueve el cambio tras condiciones.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
