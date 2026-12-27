# Rectifica tu solución · Tareas con el mismo título

[Volver al enunciado](../capitulos/13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md) · [Volver a las pistas](./13-pistas.md)

Al completar el ID 8, el ID 7 sigue pendiente aunque ambos se llamen Revisar. [] es una lista válida sin elementos; un archivo de cero bytes, JSON roto e IDs repetidos se rechazan.

Crea un proyecto de consola desechable de .NET y reemplaza su Program.cs por este ejemplo. Usa una carpeta de práctica propia.

```csharp
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.Json;

static List<Tarea> Leer(string contenido)
{
    var lista = JsonSerializer.Deserialize<List<Tarea>>(contenido)
        ?? throw new InvalidDataException("Se esperaba una lista");
    var ids = new HashSet<int>();
    foreach (var t in lista)
        if (t is null || t.Id <= 0 || string.IsNullOrWhiteSpace(t.Titulo) || !ids.Add(t.Id))
            throw new InvalidDataException("Tarea inválida o ID repetido");
    return lista;
}

static bool Completar(List<Tarea> lista, int id)
{
    var i = lista.FindIndex(t => t.Id == id);
    if (i < 0) return false;
    lista[i] = lista[i] with { Lista = true };
    return true;
}

static void Verificar(bool condicion)
{
    if (!condicion) throw new Exception("No se cumplió el resultado esperado");
}

var original = """[{"Id":7,"Titulo":"Revisar","Lista":false},{"Id":8,"Titulo":"Revisar","Lista":false}]""";
var tareas = Leer(original);
Verificar(!Completar(tareas, 99) && tareas.All(t => !t.Lista));
Verificar(Completar(tareas, 8));
using (var flujo = new FileStream("tareas-candidatas.json", FileMode.CreateNew))
    JsonSerializer.Serialize(flujo, tareas);
var vuelta = Leer(File.ReadAllText("tareas-candidatas.json"));
Verificar(!vuelta.Single(t => t.Id == 7).Lista && vuelta.Single(t => t.Id == 8).Lista);
Verificar(Leer("[]").Count == 0 && Leer(original).All(t => !t.Lista));
foreach (var invalido in new[] { "", "[", "null",
    """[{"Id":8,"Titulo":"A"},{"Id":8,"Titulo":"B"}]""" })
{
    bool fallo = false;
    try { _ = Leer(invalido); }
    catch (JsonException) { fallo = true; }
    catch (InvalidDataException) { fallo = true; }
    Verificar(fallo);
}
Console.WriteLine("Tareas comprobadas por ID; candidato separado.");

record Tarea(int Id, string Titulo, bool Lista);
```

Usa .NET 8 o posterior en una carpeta de prueba vacía. CreateNew no sobrescribe un candidato previo. El ejemplo no implementa escrituras simultáneas ni sustituye el archivo real.


## Rectificación de los tres retos 3.0

ID 2 cambia, 3 se conserva; inexistente 9 no escribe. El caso de 23 solo cambia ese ID. Ningún caso inválido ni candidato previo produce reemplazo. Valida antes de escribir y comprueba candidato leyendo; la solución original es referencia, no certificación de producción.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md)
