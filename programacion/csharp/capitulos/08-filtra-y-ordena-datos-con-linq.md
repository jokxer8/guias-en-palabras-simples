# 08 · Filtra y ordena datos con LINQ

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-representa-tareas-con-clases.md) · [Siguiente →](09-guarda-y-recupera-json.md)

Tu lista de tareas creció. Quieres ver solo las pendientes y que la más urgente aparezca primero.

## Antes de seguir

Imagina tres bandejas: en la primera quedan solo las pendientes, en la segunda se ordenan por urgencia, y en la tercera se desempatan por título. `Where`, `OrderBy` y `ThenBy` hacen esos trabajos. En `tarea => !tarea.Completada`, la flecha introduce la regla aplicada a una tarea. Predice qué entrada igual de urgente no debe aparecer porque ya está hecha.

## ¿Por qué?

La colección contiene más información de la que necesitas mostrar. No tienes que borrar ni reordenar la lista original para preparar otra vista.

## ¿Para qué?

LINQ permite construir una consulta con pasos. Where selecciona; OrderBy ordena. Aquí 1 significa más urgente que 2.

## ¿Cómo?

Usa Where para quedarte con las tareas pendientes. OrderBy compara por prioridad; ThenBy resuelve empates por título usando comparación ordinal. ToList ejecuta la consulta y materializa los resultados en una lista nueva.

![4 tareas en la lista → Where: quedan 3 → 1 Leer · 2 Anotar · 2 Probar](../assets/08-recorrido.svg)

```csharp
using System;
using System.Collections.Generic;
using System.Linq;

var tareas = new List<Tarea>
{
    new Tarea("Probar", 2, false),
    new Tarea("Leer", 1, false),
    new Tarea("Enviar", 1, true),
    new Tarea("Anotar", 2, false)
};

var pendientes = tareas
    .Where(tarea => !tarea.Completada)
    .OrderBy(tarea => tarea.Prioridad)
    .ThenBy(tarea => tarea.Titulo, StringComparer.Ordinal)
    .ToList();

if (pendientes.Count == 0) Console.WriteLine("Sin pendientes.");
foreach (var tarea in pendientes)
    Console.WriteLine($"{tarea.Prioridad} · {tarea.Titulo}");

record Tarea(string Titulo, int Prioridad, bool Completada);
```

## ¿Cuándo usarlo?

Úsalo para filtrar, ordenar o transformar colecciones. El record abrevia aquí una ficha de datos independiente; el mismo filtro funciona con objetos de una clase que exponga esas propiedades.

## Práctica: comprueba el resultado

Sustituye Program.cs y ejecuta `dotnet run`. Después marca todas las tareas como completadas. Por último, vuelve al ejemplo y sube la urgencia de Probar cambiando su prioridad a 0.

<details>
<summary>Comprueba tu resultado</summary>

La salida base es «1 · Leer», «2 · Anotar» y «2 · Probar». Con todas completadas aparece «Sin pendientes.». Con Probar de prioridad 0, sale primero.

</details>

## Un paso más

Si quitas ToList, la consulta se ejecuta al recorrerla; cambios hechos antes del recorrido pueden verse en el resultado. Aquí ToList deja un resultado concreto para contar y mostrar.

**Fuente de consulta:** [Microsoft Learn: LINQ en C#](https://learn.microsoft.com/es-es/dotnet/csharp/linq/).
