using System.Text.Json;

const string archivo = "tareas-practica.json";
if (args is ["guardar"])
{
    var tareas = new List<Tarea> { new("Leer", false) };
    File.WriteAllText(archivo, JsonSerializer.Serialize(tareas,
        new JsonSerializerOptions { WriteIndented = true }));
    Console.WriteLine("Tareas guardadas");
    return 0;
}

if (args is not ["leer"])
{
    Console.Error.WriteLine("Indica guardar o leer");
    return 2;
}

try
{
    var tareas = JsonSerializer.Deserialize<List<Tarea>>(File.ReadAllText(archivo))
        ?? throw new JsonException("Se esperaba una lista");
    foreach (var tarea in tareas)
        Console.WriteLine($"{tarea.Titulo}: {(tarea.Hecha ? "hecha" : "pendiente")}");
    return 0;
}
catch (FileNotFoundException)
{
    Console.Error.WriteLine("Primero guarda la lista de práctica");
    return 1;
}
catch (JsonException)
{
    Console.Error.WriteLine("El archivo no contiene una lista JSON válida");
    return 1;
}

record Tarea(string Titulo, bool Hecha);
