# 03 · Toma decisiones y valida texto con TryParse

[Anterior](02-guarda-datos-y-calcula-un-resultado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](04-recorre-datos-con-bucles.md)

La consola pide cuántas tareas quedan. A veces recibe `0`, otras veces `abc`, un número negativo o una línea vacía.

## Antes de seguir

`Console.ReadLine` recoge lo que escribes como texto. `int.TryParse` intenta convertir ese texto en un entero; `out` identifica dónde deja el valor convertido. El `if` todavía debe decidir si el número convertido cumple la regla. Predice qué falla primero con `abc` y qué falla con `-1`: no son el mismo problema.

## ¿Por qué?

Convertir y aplicar una regla son dos comprobaciones: algo puede ser un número y aun así no ser una cantidad válida.

## ¿Para qué?

`int.TryParse` permite responder con un mensaje claro sin usar una excepción como camino normal ante texto incorrecto.

## ¿Cómo?

`TryParse` devuelve `true` si pudo convertir el texto y deja el entero en la variable indicada con `out`. `!` invierte el booleano; `||` significa «o» y, en este caso, evita revisar el signo si la conversión falló.

![Recorrido de ejemplo: Entrada «abc»; TryParse devuelve false; Pide un entero.](../assets/03-recorrido.svg)

En el proyecto de consola del capítulo 01, reemplaza `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;

Console.Write("Tareas pendientes: ");
string? texto = Console.ReadLine();

if (!int.TryParse(texto, out int pendientes) || pendientes < 0)
{
    Console.WriteLine("Escribe un entero no negativo.");
}
else if (pendientes == 0)
{
    Console.WriteLine("No quedan tareas.");
}
else
{
    Console.WriteLine($"Pendientes: {pendientes}");
}
```

## ¿Cuándo usarlo?

Úsalo al leer enteros desde una interfaz o un archivo. Comprueba el resultado booleano antes de depender del valor convertido.

## Pruébalo tú

Escribe `abc`, `-1`, `0`, `4` y pulsa Enter sin escribir nada.

**Comprueba:** Texto, negativo y vacío muestran el aviso. `0` no deja tareas; `4` muestra `Pendientes: 4`.

## Un paso más

No confundas `out` con confirmación de éxito. Evalúa el booleano de `TryParse`: que el resultado de salida tenga un valor no vuelve válida la entrada.

**Para consultar:** [Microsoft Learn: Int32.TryParse](https://learn.microsoft.com/es-es/dotnet/api/system.int32.tryparse)
