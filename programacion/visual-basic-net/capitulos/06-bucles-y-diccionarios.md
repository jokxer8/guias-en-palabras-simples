# 06 · Bucles y diccionarios

[← Capítulo 05](05-fechas-listas-arreglos-y-enumeraciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Funciones, ByVal, ByRef y recursión

**Meta:** Recorrer varias entradas y consultar valores por una clave sin asumir que existe.

## Antes de escribir

Una tienda tiene cajas de materiales. Cada código identifica un material y su cantidad; queremos sumar las existencias y comprobar si un código solicitado existe. Un bucle evita escribir una suma por material y un diccionario permite buscar por código.

### Las piezas que vas a usar

- Retoma Dim, Integer, String, If, comparación y & de capítulos anteriores.
- `Dictionary(Of String, Integer)` es una colección de parejas: clave de texto y valor entero. La coma separa ambos tipos. Una clave es única. `New System.Collections.Generic.Dictionary(Of String, Integer)` crea uno vacío. `.Add("P01", 4)` agrega una pareja, coma entre clave y valor.
- `.Values` devuelve la colección de valores. `For Each cantidad As Integer In existencias.Values` declara una variable de recorrido y toma un valor por vuelta; `Next` cierra el bucle. `total = total + cantidad` lee el total anterior, suma y guarda el nuevo total.
- `For indice As Integer = 0 To nombres.Length - 1` recorre índices desde cero hasta el último incluido; con dos valores recorre 0 y 1. `To` marca ese límite; `Next` aumenta el índice en uno por defecto.
- `.TryGetValue("P02", encontrado)` busca una clave y devuelve True si existe; la variable encontrado recibe su cantidad. Si no existe, devuelve False y el valor predeterminado del tipo (0 para Integer). No confundas ese cero con una existencia realmente registrada: comprueba el Boolean.

### ¿Por qué?

Repetir instrucciones a mano es frágil y buscar una clave inexistente directamente puede producir una excepción.

### ¿Para qué?

Para inventarios de práctica, resúmenes y consultas sin recorrer a mano todas las parejas.

![Código único y cantidad → Recorrer valores y acumular → Buscar clave: encontrada o ausente](../assets/mapa-06.svg)

### ¿Cómo?

Reemplaza Program.vb. El primer bucle suma cantidades; el segundo recorre un arreglo de consultas. Predice qué ocurrirá con una clave registrada con cantidad cero y con una clave inexistente.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Sub Main()
        Dim existencias As New System.Collections.Generic.Dictionary(Of String, Integer)
        existencias.Add("P01", 4)
        existencias.Add("P02", 0)
        existencias.Add("P03", 7)
        Dim total As Integer = 0
        For Each cantidad As Integer In existencias.Values
            total = total + cantidad
        Next
        System.Console.WriteLine("Total: " & CStr(total))

        Dim nombres() As String = {"P02", "P99"}
        For indice As Integer = 0 To nombres.Length - 1
            Dim encontrado As Integer = 0
            If existencias.TryGetValue(nombres(indice), encontrado) Then
                System.Console.WriteLine(nombres(indice) & ": " & CStr(encontrado))
            Else
                System.Console.WriteLine(nombres(indice) & ": no existe")
            End If
        Next
    End Sub
End Module
~~~

Guarda y ejecuta `dotnet run`. Espera Total: 11, P02: 0 y P99: no existe. Cambia P03 a 9 y predice Total: 13. No agregues la misma clave dos veces con Add: causaría un error. Tampoco confundas un valor 0 con una búsqueda fallida. Si eliminas Next, el compilador señalará un bloque sin cerrar.

### ¿Cuándo usarlo?

For Each es útil si necesitas cada valor; For con índice si también necesitas la posición. Un diccionario es apropiado cuando cada clave identifica un dato único.

### Práctica

Representa tres códigos de aulas con cupos disponibles 8, 0 y 3. Calcula cuántos cupos hay y consulta primero un aula sin cupos y después una inexistente. Añade otro código con cupo 4; predice el nuevo total.

- [Pistas](../practicas/06-pistas.md)
- [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [Collections](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/concepts/collections) · [For Each](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/for-each-next-statement) · [For...Next](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/for-next-statement) · [TryGetValue](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.dictionary-2.trygetvalue). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 05](05-fechas-listas-arreglos-y-enumeraciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Funciones, ByVal, ByRef y recursión
