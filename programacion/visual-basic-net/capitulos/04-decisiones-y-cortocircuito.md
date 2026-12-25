# 04 · Decisiones y cortocircuito

[← Capítulo 03](03-opera-y-convierte-valores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Fechas, listas, arreglos y enumeraciones

**Meta:** Elegir una rama y evitar una operación inválida mediante el cortocircuito.

## Antes de escribir

La biblioteca quiere avisar si puede armar al menos un paquete completo. Si alguien escribe capacidad cero, no queremos intentar dividir. Revisaremos primero si la capacidad es válida y solo entonces realizaremos el cálculo.

### Las piezas que vas a usar

- Retoma Dim, As Integer, = para asignar, las opciones de compilación y WriteLine. La barra invertida calcula el cociente entero del capítulo 03. Los paréntesis agrupan operaciones, además de rodear argumentos.
- Una condición compara valores y produce un Boolean: `True` (verdadero) o `False` (falso). `>` significa mayor que; `>=` significa mayor o igual, `<` menor y `<=` menor o igual. En condiciones `=` compara igualdad y `<>` indica distinto. No confundas ese uso de = con la asignación.
- `If condición Then` inicia un bloque que se ejecuta si la condición es verdadera. `ElseIf` comprueba otra condición solo si las anteriores fueron falsas; `Else` cubre el caso restante. `End If` cierra el bloque. La sangría permite identificar cada rama.
- `AndAlso` exige dos condiciones verdaderas; si la primera es falsa, no evalúa la segunda. `And`, aplicado a Boolean, evalúa ambas. Esta diferencia importa si la segunda contiene una división. `OrElse` exige al menos una condición verdadera y omite la segunda si la primera ya es verdadera. A esto se le llama **cortocircuito**.
- `capacidad > 0 AndAlso (piezas \ capacidad) >= 1` primero pregunta si la capacidad es positiva. Solo si lo es calcula el cociente y lo compara con uno.

### ¿Por qué?

No toda operación se puede realizar con cualquier entrada. Una decisión protege el cálculo y explica por qué el programa elige una respuesta.

### ¿Para qué?

Para clasificar datos y evitar errores sin desactivar las reglas del compilador.

![Capacidad válida → hay un paquete → disponible o revisar](../assets/mapa-04.svg)

### ¿Cómo?

Reemplaza Program.vb del proyecto Saludo. Primero descartamos una cantidad negativa; después usamos una condición compuesta. Si la condición compuesta es falsa, diferenciamos capacidad inválida de una cantidad insuficiente.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Sub Main()
        Dim piezas As Integer = 17
        Dim capacidad As Integer = 3

        If piezas < 0 Then
            System.Console.WriteLine("Cantidad inválida")
        ElseIf capacidad > 0 AndAlso (piezas \ capacidad) >= 1 Then
            System.Console.WriteLine("Paquete disponible")
        ElseIf capacidad <= 0 Then
            System.Console.WriteLine("Capacidad inválida")
        Else
            System.Console.WriteLine("Piezas insuficientes")
        End If
    End Sub
End Module
~~~

Guarda y ejecuta `dotnet run`. Antes de cada ejecución predice la rama:

| Piezas | Capacidad | Resultado esperado |
|---:|---:|---|
| 17 | 3 | Paquete disponible |
| 2 | 3 | Piezas insuficientes |
| 17 | 0 | Capacidad inválida |
| -1 | 3 | Cantidad inválida |

Con capacidad cero, AndAlso evita la división. Para ver por qué, analiza sin ejecutar qué pasaría al sustituir AndAlso por And: la segunda expresión intentaría dividir entre cero. Conserva AndAlso. Si olvidas End If, el compilador detectará el bloque sin cerrar; restáuralo. 

### ¿Cuándo usarlo?

Cuando necesites validar una entrada antes de operar, o elegir una respuesta entre varios casos. Ordena las condiciones para rechazar datos inválidos primero; usa OrElse para validar alternativas, por ejemplo `piezas < 0 OrElse capacidad <= 0`.

### Práctica

Un taller tiene tornillos para cajas de 6. Diseña tres mensajes: entrada inválida, al menos una caja disponible, o faltan tornillos. Usa OrElse para denunciar un total negativo o capacidad no positiva; usa AndAlso en la condición que decide si procede el reparto. Predice y verifica con total 12, 5 y 12 con capacidad cero.

- [Pistas](../practicas/04-pistas.md)
- [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [If...Then...Else](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/if-then-else-statement) · [AndAlso](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/operators/andalso-operator) · [OrElse](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/operators/orelse-operator). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 03](03-opera-y-convierte-valores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Fechas, listas, arreglos y enumeraciones
