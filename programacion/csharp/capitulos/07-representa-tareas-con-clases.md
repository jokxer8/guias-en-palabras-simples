# 07 · Representa tareas con clases

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-trabaja-con-listas-y-diccionarios.md) · [Siguiente →](08-filtra-y-ordena-datos-con-linq.md)

En tu lista, cada tarea tiene título y estado. Queremos completar «Leer la guía» sin completar también «Probar el ejemplo».

## Antes de seguir

La **clase** define cómo es una tarea; cada **objeto** es una tarea concreta creada con `new`. El constructor le da un título al nacer y `Completar` cambia solo el objeto sobre el que lo llamas. Predice los dos estados si ejecutas `lectura.Completar()` y no llamas al método sobre `practica`.

## ¿Por qué?

Una variable general de completado no representa varias tareas a la vez. Cada objeto conserva su propio estado.

## ¿Para qué?

Una clase agrupa datos y operaciones. Un constructor fija el título al crear el objeto; el método Completar cambia el estado del objeto elegido.

## ¿Cómo?

Declara una clase Tarea con Titulo de solo lectura y Completada con escritura privada. Crea dos objetos con new. Llama Completar solo sobre el primero.

![Dos tareas nuevas → Completar solo la lectura → Lectura: sí · práctica: no](../assets/07-recorrido.svg)

```csharp
using System;

var lectura = new Tarea("Leer la guía");
var practica = new Tarea("Probar el ejemplo");
lectura.Completar();

Console.WriteLine($"{lectura.Titulo}: {lectura.Completada}");
Console.WriteLine($"{practica.Titulo}: {practica.Completada}");

class Tarea
{
    public string Titulo { get; }
    public bool Completada { get; private set; }

    public Tarea(string titulo)
    {
        Titulo = titulo;
    }

    public void Completar()
    {
        Completada = true;
    }
}
```

## ¿Cuándo usarlo?

Úsala cuando necesitas representar varios elementos del mismo tipo e incluir reglas u operaciones. Para un único valor simple, no necesitas crear una clase.

## Práctica: comprueba el resultado

Sustituye Program.cs del proyecto de consola y ejecuta `dotnet run`. Después invierte la llamada: completa solo practica y vuelve a ejecutar.

<details>
<summary>Comprueba tu resultado</summary>

Primero: «Leer la guía: True» y «Probar el ejemplo: False». Al invertir la llamada, los estados son False y True.

</details>

## Un paso más

Asignar `var copia = lectura;` no fabrica otra tarea: ambas variables se refieren al mismo objeto. Para una tarea independiente, crea otra instancia.

**Fuente de consulta:** [Microsoft Learn: clases en C#](https://learn.microsoft.com/es-es/dotnet/csharp/fundamentals/types/classes).
