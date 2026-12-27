# 09 · Guarda y recupera datos en JSON

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-filtra-y-ordena-datos-con-linq.md) · [Siguiente →](10-prueba-reglas-del-programa.md)

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué datos guarda una lista? Qué diferencia hay entre cerrar y conservar objetos? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** const fija nombre; args son argumentos; is ["guardar"] exige un único elemento; -- separa argumentos de dotnet. ?? throw exige lista no nula, try/catch separa fallos; ?: elige una etiqueta y && en Bash ejecuta el segundo comando si el primero termina con éxito.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

JSON es un formato de texto que conserva datos con campos y valores. **Serializar** significa pasar del objeto al texto; **deserializar** es leer ese texto para reconstruir el objeto. El ejemplo separa guardar y leer para comprobar que el dato quedó en el archivo y no solo en la memoria del primer proceso. Predice qué ocurrirá al intentar leer antes de guardar.

## ¿Por qué?

Si cierras el gestor de tareas, la lista en memoria desaparece. Un archivo permite recuperarla.

## ¿Para qué?

Para guardar objetos en un texto que una persona puede abrir y el programa puede convertir de nuevo en datos.

## ¿Cómo?

`JsonSerializer.Serialize` convierte la lista en texto y `File.WriteAllText` lo guarda. Al leer, `Deserialize` reconstruye la lista. El ejemplo usa un nombre de archivo de práctica y tiene dos modos para ejecutar en procesos separados. El modo `guardar` reemplaza el archivo de práctica; úsalo únicamente en la carpeta del ejemplo.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Lista en memoria → Guardar → archivo JSON → Cerrar el programa → Leer → reconstruir lista](../assets/09-recorrido.svg)

</details>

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

<details>
<summary>Comprueba después de predecir</summary>

Resultado esperado:

```text
Tareas guardadas
Leer: pendiente
```

</details>

## ¿Cuándo usarlo?

Para ejercicios y herramientas locales con pocos datos. Más adelante, agrega validación de campos, manejo de errores de disco y una estrategia para no sobrescribir datos válidos con una escritura incompleta.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Guarda una tarea «Bajar» pendiente y recupera en otro proceso. | Genera un archivo nuevo de práctica y recupera título y estado en otro proceso. |
| Intermedio | Guarda tres tareas con estados distintos en archivo ficticio nuevo; reabre y compara las tres. | Se recuperan los tres registros con sus estados; compara cantidad y campos con datos originales. |
| Difícil | En carpeta desechable separa caso válido, inexistente y JSON malformado; registra código de salida y confirma que lectura fallida no sobrescribe el archivo fuente. | Registra salida y código para los tres casos; demuestra que ningún fallo de lectura reemplaza la fuente. |

[Pistas progresivas](../practicas/09-pistas.md) · [Rectifica tus resultados](../practicas/09-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. const fija nombre. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Ponlo en práctica

Vuelve a guardar después de agregar `new Tarea("Probar", true)`. Luego ejecuta otra vez el modo leer. Comprueba que el archivo tiene las dos tareas.

<details>
<summary>Comprueba después de predecir</summary>

**Comprueba tu resultado:** Aparecen `Leer: pendiente` y `Probar: hecha`. Si guardas primero y después editas el archivo para que no sea JSON válido, el modo leer avisa y no lo sobrescribe.

</details>

[Para profundizar: Microsoft Learn: serializar JSON](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/how-to).


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** resuelve el reto fácil con datos nuevos, sin mirar notas.
- **7 días:** combina el reto intermedio con la operación del capítulo anterior (en el primero, repite desde preparación).
- **30 días:** plantea un caso diferente que requiera la misma regla; justifica por qué es adecuada y qué no resuelve.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.
