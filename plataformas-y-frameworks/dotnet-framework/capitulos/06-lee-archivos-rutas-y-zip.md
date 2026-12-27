# 06 · Lee archivos, rutas y ZIP

[← Capítulo 05](05-entiende-memoria-gc-y-jit.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-gestiona-ajustes-expresiones-regulares-y-cache.md)

Un taller necesita conservar una lista pequeña de materiales en un archivo y comprobar que puede recuperar el contenido desde un ZIP. Construirás una carpeta de prueba con un nombre irrepetible, guardarás un texto ficticio y lo leerás de nuevo después de extraer el ZIP.


### Antes de continuar

**Requisitos:** Proyecto aislado en Windows con .NET Framework 4.8, referencias de desarrollo y el editor indicado en 01–02; un SDK .NET moderno no sustituye esta prueba.

**Recupera sin mirar:** Recuerda texto, rutas y no usar datos reales. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `Path.Combine`, `File.WriteAllText`, `ReadAllText` y ZipFile; comparar contenido no solo nombres.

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

## Del ejemplo a una hipótesis

**Predice primero:** Predice si una copia recuperada desde ZIP debe tener exactamente el mismo texto. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando necesitas conservar una entrega ficticia y comprobar que su copia contiene el mismo texto. Una extracción local no certifica una copia de seguridad de producción.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

En carpeta única guarda `nota.txt` con «Prueba» y lee su contenido.

**Aceptación:** Registra carpeta de laboratorio y contenido escrito/leído; conserva originales sin sobrescribir.

#### 2 · Intermedia — transferencia

En otra carpeta temporal única, crea dos archivos: inventario.txt con «Mesa: 2» y notas.txt con «Revisado». Comprime ambos, extrae en un destino nuevo y compara los dos textos recuperados. Cambia únicamente la copia de notas y explica por qué deja de coincidir.

**Aceptación:** Compara contenido de ambos archivos extraídos con originales y registra la diferencia tras modificar solo copia.

#### 3 · Difícil — creación y diagnóstico

Guarda dos notas originales ficticias, comprime en ZIP fuera de origen y extrae a carpeta nueva; altera copia de una nota y compara.

**Incidencia sin causa revelada:** ZIP falla porque destino existe o está dentro del origen. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Entrega rutas de origen/ZIP/extracción, cotejo de contenido antes y después, y diagnóstico de un destino conflictivo sin borrar archivos automáticamente.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Diseña origen con a.txt="Uno", b.txt="Dos"; ZIP externo y extracción nueva. Cambia solo b extraído a "Tres"; establece qué texto difiere.
- **7 días:** resuelve la recuperación de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2), indicando qué parte aplica a Path, File, ZIP y extracción.
- **30 días:** completa la transferencia de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Path.Combine](https://learn.microsoft.com/en-us/dotnet/api/system.io.path.combine?view=netframework-4.8) · [File.WriteAllText](https://learn.microsoft.com/en-us/dotnet/api/system.io.file.writealltext?view=netframework-4.8) · [ZipFile](https://learn.microsoft.com/en-us/dotnet/api/system.io.compression.zipfile?view=netframework-4.8).

[← Capítulo 05](05-entiende-memoria-gc-y-jit.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-gestiona-ajustes-expresiones-regulares-y-cache.md)

**Siguiente:** [Siguiente · capítulo 07](07-gestiona-ajustes-expresiones-regulares-y-cache.md) cuando hayas terminado las prácticas.
