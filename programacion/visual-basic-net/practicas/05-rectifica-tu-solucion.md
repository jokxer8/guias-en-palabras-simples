# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-fechas-listas-arreglos-y-enumeraciones.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

11 octubre 2027; el turno índice 1 vale 30.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Lista Count pasa 2→3; segundo turno 40; mensaje de estado depende de enum y no de texto libre.

**Diagnóstico orientativo:** Se usa Count en arreglo como si fuera lista: revisa diferencia Length y Count según objeto.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
