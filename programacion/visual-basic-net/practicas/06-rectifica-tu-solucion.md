# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-bucles-y-diccionarios.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

B existe con 0, C no existe; Boolean de éxito no es lo mismo que valor.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Suma 7 y luego 10; clave inexistente no debe confundirse con cero.

**Diagnóstico orientativo:** La consulta de código inexistente falla: comprueba TryGetValue en lugar de indexador directo.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
