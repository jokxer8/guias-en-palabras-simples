# 06 · Trabaja con listas y diccionarios

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-divide-una-tarea-en-metodos.md) · [Siguiente →](07-representa-tareas-con-clases.md)

Necesitas mostrar tareas en el orden en que llegaron y consultar una duración estimada por nombre.

## Antes de seguir

Imagina una libreta en orden de llegada y una tabla aparte que relaciona nombre con minutos. `List<string>` es la libreta; `Dictionary<string, int>` es la tabla. `TryGetValue` separa dos cosas que se parecen en pantalla: «esta tarea dura cero» y «esta tarea no tiene duración registrada». Predice cuál de las tareas cae en cada caso.

## ¿Por qué?

Orden de presentación y búsqueda por clave son dos necesidades distintas.

## ¿Para qué?

Una List<T> guarda una secuencia; un Dictionary<TKey, TValue> relaciona una clave con un valor.

## ¿Cómo?

Añade elementos a la lista con Add. Usa claves únicas en el diccionario. TryGetValue te permite distinguir una clave ausente de un valor válido igual a cero.

![Ejemplo: Leer | Entregar | Revisar; Consulta cada nombre; 15 · 0 · sin estimación.](../assets/06-recorrido.svg)

En el proyecto de consola de la guía, sustituye todo el contenido de `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;
using System.Collections.Generic;

var tareas = new List<string> { "Leer", "Entregar" };
tareas.Add("Revisar");

var minutos = new Dictionary<string, int>
{
    ["Leer"] = 15,
    ["Entregar"] = 0
};

foreach (string tarea in tareas)
{
    if (minutos.TryGetValue(tarea, out int duracion))
        Console.WriteLine($"{tarea}: {duracion} min");
    else
        Console.WriteLine($"{tarea}: sin estimación");
}
```

## ¿Cuándo usarlo?

Usa una lista para recorrer datos en orden y un diccionario cuando una clave identifica el dato que quieres recuperar.

## Práctica: comprueba qué cambió

Añade ["Revisar"] = 5 al diccionario. Después quita la clave «Entregar» y compara.

<details>
<summary>Comprueba tu resultado</summary>

«Revisar» cambia de «sin estimación» a «5 min». «Entregar» muestra 0 min solo mientras su clave existe.

</details>

## Un paso más

En una aplicación real, dos tareas pueden tener el mismo título. Usa un identificador único para el diccionario y deja el nombre como dato de presentación.

**Fuente de consulta:** [Microsoft Learn: Dictionary.TryGetValue](https://learn.microsoft.com/es-es/dotnet/api/system.collections.generic.dictionary-2.trygetvalue).
