# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-clases-y-encapsulacion.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Crea clase Caja con campo privado y método público, antes de Module Program:

~~~vb
Class Caja
    Private cantidad As Integer
    Public ReadOnly Property Ocupados As Integer
        Get
            Return cantidad
        End Get
    End Property
    Public Function Agregar(ByVal n As Integer) As Boolean
        If n <= 0 OrElse n > 3-cantidad Then Return False
        cantidad = cantidad+n
        Return True
    End Function
End Class
~~~
En Main, Dim caja As New Caja; llama Agregar(2) y después Agregar(2), muestra Boolean y Ocupados tras cada llamada: True/2, False/2.

**Si tu intento falla:**  segundo +2 se rechaza conservando 2.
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

**Si tu intento falla:** Añadir 0 no debe devolver éxito si la regla exige positivo; primer casillero sigue 4, segundo 1.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Crea clase Estante fuera de Module Program:

~~~vb
Class Estante
    Private cantidad As Integer
    Public ReadOnly Property Ocupados As Integer
        Get
            Return cantidad
        End Get
    End Property
    Public Function Ocupar(ByVal n As Integer) As Boolean
        If n <= 0 OrElse n > 5-cantidad Then Return False
        cantidad = cantidad + n
        Return True
    End Function
End Class
~~~
Dentro de Main:

~~~vb
Dim a As New Estante
Dim b As New Estante
Console.WriteLine(a.Ocupar(0))
Console.WriteLine(a.Ocupados)
Console.WriteLine(a.Ocupar(4))
Console.WriteLine(a.Ocupados)
Console.WriteLine(a.Ocupar(1))
Console.WriteLine(a.Ocupados)
Console.WriteLine(a.Ocupar(2))
Console.WriteLine(a.Ocupados)
Console.WriteLine(b.Ocupar(3))
Console.WriteLine(b.Ocupados)
Console.WriteLine(a.Ocupados)
~~~
A: False/0, True/4, True/5, False/5; B True/3; al final A permanece 5. La validación se hace antes de asignar, y cantidad es un campo por instancia.

**Diagnóstico orientativo:** Una petición rechazada cambia cantidad: localiza asignación antes de validación y mueve el cambio tras condiciones.

**Si tu intento falla:** Si ambos estantes comparten contador, petición al segundo altera primero; usa campo de instancia, no compartido.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Casillero con capacidad 4, intenta ocupar 3 y 2, verifica estados. Conserva tu predicción y registra qué ocurrió.
