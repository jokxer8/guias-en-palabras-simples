# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-bucles-y-diccionarios.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dentro de Main:

~~~vb
Dim cupos As New System.Collections.Generic.Dictionary(Of String,Integer)
cupos.Add("A",2)
cupos.Add("B",0)
Dim valor As Integer = 0
Console.WriteLine(cupos.TryGetValue("B",valor))
Console.WriteLine(valor)
Console.WriteLine(cupos.TryGetValue("C",valor))
~~~
True,0,False. Lee el valor de B solo tras éxito; C es ausente, no registro de cero.

**Si tu intento falla:** El valor cero no prueba ausencia: registra éxito para B y fallo para C.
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

**Si tu intento falla:** No sumes claves ni cuentes filas: suma cantidades registradas y después agrega 4.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dentro de Main:

~~~vb
Dim cupos As New System.Collections.Generic.Dictionary(Of String,Integer)
cupos.Add("X",5)
cupos.Add("Y",2)
cupos.Add("Z",0)
Dim total As Integer = 0
For Each cantidad As Integer In cupos.Values
    total = total + cantidad
Next
Console.WriteLine(total)
cupos.Add("W",3)
total = 0
For Each cantidad As Integer In cupos.Values
    total = total + cantidad
Next
Console.WriteLine(total)
Dim valor As Integer = 0
If cupos.TryGetValue("A",valor) Then
    Console.WriteLine(valor)
Else
    Console.WriteLine("Ausente")
End If
~~~
7,10,Ausente. Reinicializa total antes de segundo recorrido: si no, acumularía 17. La consulta segura distingue clave inexistente de Z cuyo valor sí es 0.

**Diagnóstico orientativo:** La consulta de código inexistente falla: comprueba TryGetValue en lugar de indexador directo.

**Si tu intento falla:** Indexar directamente clave ausente puede lanzar excepción; usa TryGetValue y no inventes valor válido.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Diccionario X=4,Y=0; consulta Y y Z y distingue Boolean de valor. Conserva tu predicción y registra qué ocurrió.
