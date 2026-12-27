# 08 · Filtra y ordena datos con LINQ

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-representa-tareas-con-clases.md) · [Siguiente →](09-guarda-y-recupera-json.md)

Tu lista de tareas creció. Quieres ver solo las pendientes y que la más urgente aparezca primero.

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Cómo representa una clase una tarea? Cómo distingues dato pendiente? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** record define aquí un tipo compacto con las propiedades de sus parámetros; => es una expresión lambda, ! niega. Cada llamada encadenada trabaja sobre el resultado de la anterior. StringComparer.Ordinal da desempate por orden ordinal.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Imagina tres bandejas: en la primera quedan solo las pendientes, en la segunda se ordenan por urgencia, y en la tercera se desempatan por título. `Where`, `OrderBy` y `ThenBy` hacen esos trabajos. En `tarea => !tarea.Completada`, la flecha introduce la regla aplicada a una tarea. Predice qué entrada igual de urgente no debe aparecer porque ya está hecha.

## ¿Por qué?

La colección contiene más información de la que necesitas mostrar. No tienes que borrar ni reordenar la lista original para preparar otra vista.

## ¿Para qué?

LINQ permite construir una consulta con pasos. Where selecciona; OrderBy ordena. Aquí 1 significa más urgente que 2.

## ¿Cómo?

Usa Where para quedarte con las tareas pendientes. OrderBy compara por prioridad; ThenBy resuelve empates por título usando comparación ordinal. ToList ejecuta la consulta y materializa los resultados en una lista nueva.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![4 tareas en la lista → Where: quedan 3 → 1 Leer · 2 Anotar · 2 Probar](../assets/08-recorrido.svg)

</details>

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

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Consulta pendientes de A1=true y B2=false, conserva lista total. | La vista contiene únicamente los pendientes y la lista fuente mantiene todos los registros. |
| Intermedio | Pendientes Título Z(1), A(1), B(2) y hecha X(0); filtra y ordena con empate. | Orden ascendente de prioridad, desempate ordinal por título y exclusión de la tarea hecha. |
| Difícil | Tres fichas pendientes y una hecha, dos con prioridad igual y título distinto; cambia una prioridad, marca todas hechas y registra ambos resultados sin borrar la lista. | La vista cambia con la prioridad y queda vacía al completar todo sin borrar registros de la lista. |

[Pistas progresivas](../practicas/08-pistas.md) · [Rectifica tus resultados](../practicas/08-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. record define aquí un tipo compacto con las propiedades de sus parámetros. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Práctica: comprueba el resultado

Sustituye Program.cs y ejecuta `dotnet run`. Después marca todas las tareas como completadas. Por último, vuelve al ejemplo y sube la urgencia de Probar cambiando su prioridad a 0.

<details>
<summary>Comprueba tu resultado</summary>

La salida base es «1 · Leer», «2 · Anotar» y «2 · Probar». Con todas completadas aparece «Sin pendientes.». Con Probar de prioridad 0, sale primero.

</details>

## Un paso más

Si quitas ToList, la consulta se ejecuta al recorrerla; cambios hechos antes del recorrido pueden verse en el resultado. Aquí ToList deja un resultado concreto para contar y mostrar.

**Fuente de consulta:** [Microsoft Learn: LINQ en C#](https://learn.microsoft.com/es-es/dotnet/csharp/linq/).


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** resuelve el reto fácil con datos nuevos, sin mirar notas.
- **7 días:** combina el reto intermedio con la operación del capítulo anterior (en el primero, repite desde preparación).
- **30 días:** plantea un caso diferente que requiera la misma regla; justifica por qué es adecuada y qué no resuelve.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.
