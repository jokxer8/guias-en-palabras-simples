# 09 · Guarda y recupera datos en JSON

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-filtra-y-ordena-datos-con-linq.md) · [Siguiente →](10-prueba-reglas-del-programa.md)

## Antes de seguir

JSON es un formato de texto que conserva datos con campos y valores. **Serializar** significa pasar del objeto al texto; **deserializar** es leer ese texto para reconstruir el objeto. El ejemplo separa guardar y leer para comprobar que el dato quedó en el archivo y no solo en la memoria del primer proceso. Predice qué ocurrirá al intentar leer antes de guardar.

## ¿Por qué?

Si cierras el gestor de tareas, la lista en memoria desaparece. Un archivo permite recuperarla.

## ¿Para qué?

Para guardar objetos en un texto que una persona puede abrir y el programa puede convertir de nuevo en datos.

## ¿Cómo?

`JsonSerializer.Serialize` convierte la lista en texto y `File.WriteAllText` lo guarda. Al leer, `Deserialize` reconstruye la lista. El ejemplo usa un nombre de archivo de práctica y tiene dos modos para ejecutar en procesos separados. El modo `guardar` reemplaza el archivo de práctica; úsalo únicamente en la carpeta del ejemplo.

![Lista en memoria → Guardar → archivo JSON → Cerrar el programa → Leer → reconstruir lista](../assets/09-recorrido.svg)

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos. Si trabajas en una carpeta vacía, crea el proyecto con `dotnet new console` y sustituye el `Program.cs` generado por el de este capítulo.

**[Program.cs](../ejemplos/09/Program.cs)**

```csharp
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
```

Ejecuta:

```bash
dotnet run -- guardar && dotnet run -- leer
```

Resultado esperado:

```text
Tareas guardadas
Leer: pendiente
```

## ¿Cuándo usarlo?

Para ejercicios y herramientas locales con pocos datos. Más adelante, agrega validación de campos, manejo de errores de disco y una estrategia para no sobrescribir datos válidos con una escritura incompleta.

## Ponlo en práctica

Vuelve a guardar después de agregar `new Tarea("Probar", true)`. Luego ejecuta otra vez el modo leer. Comprueba que el archivo tiene las dos tareas.

**Comprueba tu resultado:** Aparecen `Leer: pendiente` y `Probar: hecha`. Si guardas primero y después editas el archivo para que no sea JSON válido, el modo leer avisa y no lo sobrescribe.

[Para profundizar: Microsoft Learn: serializar JSON](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/how-to).
