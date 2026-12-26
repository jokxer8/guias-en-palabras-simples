# 05 · Fechas, listas, arreglos y enumeraciones

[← Capítulo 04](04-decisiones-y-cortocircuito.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Bucles y diccionarios

**Meta:** Representar días, cupos fijos, citas variables y estados con tipos claros.

## Antes de escribir

Una biblioteca reserva salas para dos turnos. Los minutos disponibles por turno son fijos, pero la lista de reservas crece. Una reserva puede estar pendiente o confirmada. Acertar con el tipo de cada dato evita mezclar el día con texto o los estados con números sin significado.

### Las piezas que vas a usar

- Retoma Dim, As, =, Option Strict On, Option Explicit On, Option Infer On y Console.WriteLine. El punto accede a miembros de una estructura; la coma separa argumentos o elementos, y & une texto.
- `Date` representa una fecha y hora. `New Date(2027, 1, 6)` crea el 6 de enero de 2027 a medianoche: año, mes, día, sin ambigüedad de texto. `New` crea una instancia. `.Day` lee el día como entero; `.AddDays(1)` devuelve una nueva fecha un día después, sin cambiar la original.
- `Dim minutos() As Integer = {40, 60}` crea un arreglo, colección fija de dos enteros. Los paréntesis vacíos indican arreglo, las llaves contienen sus valores y las comas los separan. Los índices empiezan en cero: `minutos(0)` vale 40; `.Length` devuelve 2.
- `New System.Collections.Generic.List(Of String)` crea una lista de textos inicialmente vacía. `Of String` limita qué tipo admite la lista; la ruta con puntos identifica la biblioteca. `.Add("Rosa")` agrega un texto; `.Count` devuelve cuántos elementos hay. Los índices también comienzan en cero.
- `Enum EstadoReserva` declara un tipo con nombres para estados posibles; cada miembro es una constante entera. `End Enum` lo cierra. `EstadoReserva.Confirmada` selecciona ese miembro. En este ejemplo `CStr` convierte números en texto para unirlos al mensaje.

### ¿Por qué?

El programa debe recordar datos que cambian y otros que tienen una cantidad fija, sin depender de posiciones o números mágicos para expresar un estado.

### ¿Para qué?

Para representar un calendario sencillo sin instalar una base de datos.

![Fecha: 6 de enero + un día → Arreglo fijo: minutos por turno → Lista variable y estado de reserva](../assets/mapa-05.svg)

### ¿Cómo?

Sustituye Program.vb del proyecto de práctica. Primero prepara los turnos, luego crea dos reservas y consulta sus cantidades. La enumeración se declara fuera de Main, dentro del módulo.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Enum EstadoReserva
        Pendiente
        Confirmada
    End Enum

    Sub Main()
        Dim fecha As Date = New Date(2027, 1, 6)
        Dim siguiente As Date = fecha.AddDays(1)
        Dim minutos() As Integer = {40, 60}
        Dim reservas As New System.Collections.Generic.List(Of String)
        reservas.Add("Rosa")
        reservas.Add("Luis")
        Dim estado As EstadoReserva = EstadoReserva.Confirmada

        System.Console.WriteLine("Día siguiente: " & CStr(siguiente.Day))
        System.Console.WriteLine("Primer turno: " & CStr(minutos(0)))
        System.Console.WriteLine("Turnos: " & CStr(minutos.Length))
        System.Console.WriteLine("Reservas: " & CStr(reservas.Count))
        If estado = EstadoReserva.Confirmada Then
            System.Console.WriteLine("Confirmada")
        End If
    End Sub
End Module
~~~

Antes de guardar y ejecutar `dotnet run`, anota: día siguiente 7, primer turno 40, turnos 2, reservas 2 y el mensaje Confirmada. Agrega una tercera reserva: el número de turnos no debe variar. Cambia el estado a Pendiente y comprueba que desaparece el último mensaje. No uses el índice 2 en un arreglo de dos elementos: produciría un error de ejecución. Si el compilador rechaza un número que se agrega a la lista, revisa el tipo String en vez de quitar Option Strict.

### ¿Cuándo usarlo?

Usa Date para cálculos de calendario, arreglos para grupos de tamaño fijo, listas para grupos que crecen y Enum para nombres de estados. Los estados pueden requerir otras validaciones si proceden de datos externos.

### Práctica

Una sala de ensayo abre el 12 de febrero de 2027 con dos turnos de 25 y 45 minutos. Registra tres grupos y un estado Disponible u Ocupada. Muestra el día posterior, la duración del segundo turno y el total de grupos. Cambia el estado para que el mensaje final aparezca solo cuando esté ocupada.

- [Pistas](../practicas/05-pistas.md)
- [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [Arrays](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/arrays/index) · [Collections](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/concepts/collections) · [Enum](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/constants-enums/how-to-declare-enumerations) · [DateTime](https://learn.microsoft.com/en-us/dotnet/api/system.datetime). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 04](04-decisiones-y-cortocircuito.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Bucles y diccionarios
