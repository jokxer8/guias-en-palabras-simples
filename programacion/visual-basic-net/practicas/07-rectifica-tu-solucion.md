# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-funciones-byval-byref-y-recursion.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

En Module Program fuera de Main:

~~~vb
Function Minutos(ByVal dias As Integer, ByVal diario As Integer) As Integer
    Return dias * diario
End Function
~~~
Llama desde Main `Console.WriteLine(Minutos(3,10))` y `Console.WriteLine(Minutos(0,8))`: 30 y 0.

**Si tu intento falla:** Si usas Sub no existe el valor de retorno para calcular minutos.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

**Si tu intento falla:** Calcula tarjetas antes de entregar, luego reduce sobres sin negativos y usa nuevo valor en suma.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Define en Module Program fuera de Main:

~~~vb
Sub Reducir(ByRef pendiente As Integer)
    If pendiente > 0 Then pendiente = pendiente - 1
End Sub
Sub ReducirCopia(ByVal pendiente As Integer)
    If pendiente > 0 Then pendiente = pendiente - 1
End Sub
Function SumaHasta(ByVal n As Integer) As Integer
    If n <= 0 Then Return 0
    Return n + SumaHasta(n-1)
End Function
~~~
En Main:

~~~vb
Dim original As Integer = 1
ReducirCopia(original)
Console.WriteLine(original)
Reducir(original)
Console.WriteLine(original)
Reducir(original)
Console.WriteLine(original)
Console.WriteLine(SumaHasta(4))
Console.WriteLine(SumaHasta(0))
~~~
1,0,0,10,0. ReducirCopia no altera original; SumaHasta(4)=4+3+2+1+0. Si el caso base falta, 0 sigue descendiendo sin terminar; pon la comprobación antes de llamar recursivamente.

**Diagnóstico orientativo:** La recursión no termina para 0: revisa caso base antes de llamar nuevamente.

**Si tu intento falla:** Si recursión no contempla 0, baja indefinidamente; comprueba base antes de llamar a n-1.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Define minutos(4,8) y (0,6), comprueba retorno. Conserva tu predicción y registra qué ocurrió.
