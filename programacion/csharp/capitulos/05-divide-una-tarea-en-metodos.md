# 05 · Divide una tarea en métodos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-recorre-datos-con-bucles.md) · [Siguiente](06-trabaja-con-listas-y-diccionarios.md)

Un gestor de tareas necesita saber cuántas faltan. El cálculo no tiene por qué depender de la consola.

## Antes de seguir

Un método es una tarea con nombre. `total` y `completadas` son parámetros que reciben valores de una llamada; `return` devuelve el resultado sin escribirlo en la terminal. La salida sigue a cargo de `Console.WriteLine`. Antes de abrir el programa, calcula qué recibe esa instrucción cuando el método se llama con 5 y 2.

## ¿Por qué?

Puedes probar el cálculo y cambiar la presentación sin mezclar ambas cosas.

## ¿Para qué?

Un método recibe parámetros y puede devolver un resultado con return; su tipo declara qué devuelve.

## ¿Cómo?

En Program, Pendientes recibe total y completadas. Main lo llama y muestra el resultado. static permite llamarlo sin crear un objeto Program; no necesitas crear clases nuevas en esta práctica.

![Ejemplo: 5 tareas · 2 completadas; Pendientes(5, 2); Quedan 3.](../assets/05-recorrido.svg)

En el proyecto de consola de la guía, sustituye todo el contenido de `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;

class Program
{
    static int Pendientes(int total, int completadas)
    {
        return total - completadas;
    }

    static void Main()
    {
        Console.WriteLine(Pendientes(5, 2));
        Console.WriteLine(Pendientes(5, 5));
    }
}
```

## ¿Cuándo usarlo?

Úsalo cuando puedas nombrar una tarea concreta y quieras probarla por separado. Aquí suponemos 0 ≤ completadas ≤ total.

## Práctica: comprueba qué cambió

Cambia la primera llamada a Pendientes(8, 3) y ejecuta; después prueba Pendientes(0, 0).

<details>
<summary>Comprueba tu resultado</summary>

La salida base es 3 y 0. Las pruebas nuevas devuelven 5 y 0.

</details>

## Un paso más

Decide qué hará el programa si alguien informa más completadas que el total. Esa validación no está en este ejemplo.

**Fuente de consulta:** [Microsoft Learn: métodos](https://learn.microsoft.com/es-es/dotnet/csharp/methods).
