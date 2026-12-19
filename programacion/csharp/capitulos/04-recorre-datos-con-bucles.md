# 04 · Recorre datos con bucles

[Anterior](03-toma-decisiones-y-valida-texto-con-tryparse.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](05-divide-una-tarea-en-metodos.md)

Una lista de verificación tiene tres tareas: dos completas y una pendiente. Quieres leerlas sin decidir a mano cuántas revisar cada vez.

## Antes de seguir

Un arreglo junta varios datos del mismo tipo; aquí `bool` significa «verdadero o falso». A diferencia de una condición suelta, `foreach` vuelve a aplicar la misma comprobación para cada dato. Sigue el contador con `true`, `false`, `true`: predice cuántas veces sube y cuántas tareas hay en total.

## ¿Por qué?

`foreach` pide un elemento a la vez y se detiene cuando ya no quedan elementos.

## ¿Para qué?

Sirve para recorrer todos los datos y combinar el recorrido con una regla sencilla, como contar los `true`.

## ¿Cómo?

`bool` solo admite `true` o `false`. En cada vuelta, `completa` toma el valor siguiente del arreglo. El contador aumenta únicamente con `true`; `Length` da el total, incluidas las tareas pendientes.

![Recorrido de ejemplo: true, false, true; Contador 0 → 1 → 1 → 2; 2 de 3.](../assets/04-recorrido.svg)

En el proyecto de consola del capítulo 01, reemplaza `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;

bool[] tareasCompletas = { true, false, true };
int terminadas = 0;
foreach (bool completa in tareasCompletas)
{
    if (completa)
    {
        terminadas++;
    }
}
Console.WriteLine($"Terminadas: {terminadas} de {tareasCompletas.Length}");
```

## ¿Cuándo usarlo?

Úsalo si necesitas los valores y no la posición. El arreglo de este ejemplo es un grupo fijo de datos; las listas que pueden crecer se verán más adelante.

## Pruébalo tú

Cambia la inicialización a `{ }`, `{ false, false }` y `{ true, false, true }`.

**Comprueba:** Los resultados deben ser `0 de 0`, `0 de 2` y `2 de 3`, respectivamente.

## Un paso más

Si la pregunta cambia a «¿en qué posición está?», considera `for` con un índice. Para contar estados, `foreach` evita manejarlo.

**Para consultar:** [Microsoft Learn: instrucciones de iteración en C#](https://learn.microsoft.com/es-es/dotnet/csharp/language-reference/statements/iteration-statements)
