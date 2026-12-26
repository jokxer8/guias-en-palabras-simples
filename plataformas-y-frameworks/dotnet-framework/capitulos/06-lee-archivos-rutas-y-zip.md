# 06 · Lee archivos, rutas y ZIP

[← Capítulo 05](05-entiende-memoria-gc-y-jit.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Gestiona ajustes, expresiones regulares y caché

Un taller necesita conservar una lista pequeña de materiales en un archivo y comprobar que puede recuperar el contenido desde un ZIP. Construirás una carpeta de prueba con un nombre irrepetible, guardarás un texto ficticio y lo leerás de nuevo después de extraer el ZIP.

## Las piezas que vas a usar

- `using System.IO;` permite trabajar con archivos y rutas. `Path.GetTempPath()` devuelve la ubicación temporal del usuario; `Path.Combine` une segmentos de ruta con el separador correcto. Sus argumentos se separan por comas.
- `Guid.NewGuid().ToString("N")` crea un identificador nuevo y lo convierte a texto sin guiones. La suma `+` entre textos los concatena. Así evitamos reutilizar una carpeta anterior.
- `Directory.CreateDirectory` crea la carpeta indicada y sus padres si faltan. Llama al método con la ruta entre paréntesis.
- `File.WriteAllText(ruta, texto)` crea o reemplaza un archivo textual; hazlo solo en el directorio nuevo. ReadAllText lee todo su texto y cierra el archivo. 
- `using System.IO.Compression;` aporta ZipFile. Para .NET Framework 4.8, agrega mediante Referencias del proyecto los ensamblados disponibles System.IO.Compression y System.IO.Compression.FileSystem. Una referencia permite compilar con una biblioteca ya disponible; no instales dependencias.
- CreateFromDirectory empaqueta una carpeta; el ZIP debe estar fuera de ella. ExtractToDirectory recupera archivos en un destino separado que no contiene archivos previos. Aquí solo se extrae nuestro ZIP, no uno desconocido.
- `==` comprueba igualdad. Cuando compara dos strings, devuelve True si su contenido textual coincide. `=` asigna, no compara. 

### ¿Por qué?

Una copia no tiene valor si no sabes recuperarla.

### ¿Para qué?

Para comprobar escritura, lectura, compresión y extracción sin tocar un documento existente.

### ¿Cómo?

En otro proyecto de consola .NET Framework 4.8, con las referencias anteriores, usa Program.cs. Predice el texto y la igualdad final. Conserva el nombre de la carpeta para revisar, sin borrar nada automáticamente.

~~~csharp
using System;
using System.IO;
using System.IO.Compression;

class Program
{
    static void Main()
    {
        string raiz = Path.Combine(Path.GetTempPath(),
            "Taller_" + Guid.NewGuid().ToString("N"));
        string origen = Path.Combine(raiz, "origen");
        Directory.CreateDirectory(origen);
        string archivo = Path.Combine(origen, "materiales.txt");
        File.WriteAllText(archivo, "Papel: 4");
        string zip = Path.Combine(raiz, "entrega.zip");
        string destino = Path.Combine(raiz, "copia");
        ZipFile.CreateFromDirectory(origen, zip);
        ZipFile.ExtractToDirectory(zip, destino);
        string texto = File.ReadAllText(Path.Combine(destino, "materiales.txt"));
        Console.WriteLine(texto);
        Console.WriteLine(texto == File.ReadAllText(archivo));
        Console.WriteLine(raiz);
    }
}
~~~

Esperamos Papel: 4, True y una ruta temporal variable. El ZIP no vive dentro de origen, por lo que no intenta empaquetarse a sí mismo. El destino conserva una copia separada. Si ZipFile no se reconoce, comprueba referencias del Framework, no cambies a otro destino. Si no tienes acceso a temporales o aparece IOException, detén la ejecución, no amplíes permisos ni uses otra carpeta real. Puedes inspeccionar solo la carpeta generada y conservarla como evidencia; no se prueban archivos externos ni restauraciones completas.

![Carpeta nueva → Archivo de texto → ZIP y copia](../assets/mapa-06.svg)

### ¿Cuándo usarlo?

Cuando necesitas conservar una entrega ficticia y comprobar que su copia contiene el mismo texto. Una extracción local no certifica una copia de seguridad de producción.

### Práctica

En otra carpeta temporal única, crea dos archivos: inventario.txt con «Mesa: 2» y notas.txt con «Revisado». Comprime ambos, extrae en un destino nuevo y compara los dos textos recuperados. Cambia únicamente la copia de notas y explica por qué deja de coincidir.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas, no pruebas ejecutadas.

Fuentes: [Path.Combine](https://learn.microsoft.com/en-us/dotnet/api/system.io.path.combine?view=netframework-4.8) · [File.WriteAllText](https://learn.microsoft.com/en-us/dotnet/api/system.io.file.writealltext?view=netframework-4.8) · [ZipFile](https://learn.microsoft.com/en-us/dotnet/api/system.io.compression.zipfile?view=netframework-4.8).

[← Capítulo 05](05-entiende-memoria-gc-y-jit.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Gestiona ajustes, expresiones regulares y caché
