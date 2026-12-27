# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-fechas-listas-arreglos-y-enumeraciones.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dentro de Main:

~~~vb
Dim fecha As Date = New Date(2027,10,10)
Dim turnos() As Integer = {15,30}
Console.WriteLine(fecha.AddDays(1).Day)
Console.WriteLine(turnos(1))
~~~
11 (octubre de 2027) y 30; fecha original sigue día 10.

**Si tu intento falla:** Fecha original no cambia al llamar AddDays si no reasignas.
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

**Si tu intento falla:** El segundo turno está en índice 1; estado se evalúa por Enum, no por texto escrito.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Declara Enum dentro de Module Program, antes de Main, con Disponible y Ocupada; usa Main:

~~~vb
Dim turnos() As Integer = {20,40}
Dim nombres As New System.Collections.Generic.List(Of String)
nombres.Add("A")
nombres.Add("B")
Dim estado As EstadoSala = EstadoSala.Disponible
Console.WriteLine(nombres.Count)
nombres.Add("C")
estado = EstadoSala.Ocupada
Console.WriteLine(nombres.Count)
Console.WriteLine(turnos.Length)
Console.WriteLine(turnos(1))
If estado = EstadoSala.Ocupada Then
    Console.WriteLine("Ocupada")
End If
~~~
Declara `Enum EstadoSala`, líneas `Disponible`, `Ocupada` y `End Enum` como en la práctica intermedia. Sale 2,3,2,40,Ocupada; Count pertenece a lista y Length al arreglo. No cambia número de turnos al añadir un nombre.

**Diagnóstico orientativo:** Se usa Count en arreglo como si fuera lista: revisa diferencia Length y Count según objeto.

**Si tu intento falla:** Usar Count como propiedad del array no corresponde al ejemplo; usa Length, reserva Count para List.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Con fecha 30 abril 2027 y turnos [20,35], imprime día siguiente y segundo turno. Conserva tu predicción y registra qué ocurrió.
