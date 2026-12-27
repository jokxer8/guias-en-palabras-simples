# 09 · Guarda y recupera datos en JSON

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-filtra-y-ordena-datos-con-linq.md)

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué datos guarda una lista? Qué diferencia hay entre cerrar y conservar objetos? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Protagonista de hoy: conservar objetos entre ejecuciones.** JSON es un formato de texto que conserva datos con campos y valores. **Serializar** significa convertir objetos a ese texto; **deserializar** es reconstruir los objetos desde el texto. Vamos a entender primero esa transformación y después las piezas auxiliares para escoger el modo o atender errores.

1. `const string archivo = "tareas-practica.json";` fija el nombre y no permite modificarlo después. El archivo debe estar en la carpeta de práctica actual.
2. `JsonSerializer.Serialize(tareas)` devuelve el texto JSON; todavía no escribe un archivo. Por separado, `File.WriteAllText(archivo, texto)` guarda un texto. `File.ReadAllText(archivo)` lo recupera. En estos ejemplos usa nombres de práctica, porque WriteAllText reemplaza el archivo.
3. `JsonSerializer.Deserialize<List<Tarea>>(texto)` reconstruye una lista del tipo indicado entre los signos `< >`. Si el texto representa `null`, no habrá una lista; `?? throw new JsonException(...)` obliga a tratar esa ausencia como error en vez de intentar recorrerla.
4. En el ejemplo completo vas a encontrar instrucciones auxiliares de consola. `args` reúne los argumentos que escribiste después del comando; el patrón `args is ["guardar"]` pregunta si hay exactamente un argumento y si coincide con guardar. `is not` pregunta lo contrario. La expresión `condicion ? "hecha" : "pendiente"` elige **uno** de los textos, como if/else. `try/catch` permite atender una excepción concreta; `return 0` indica éxito y `return 1` o `return 2` indican un caso fallido en este programa. No se exige modificar estos auxiliares todavía.

`!= null` verifica que exista una lista; Count indica el número de elementos. Antes del ejemplo largo, prueba esta pequeña versión en un proyecto nuevo. Predice el texto y explica qué sucede entre la lista original y la recuperada; no se escribe aún ningún archivo:

~~~csharp
using System.Text.Json;

var nombres = new List<string> { "Leer", "Probar" };
string texto = JsonSerializer.Serialize(nombres);
Console.WriteLine(texto);
var vuelta = JsonSerializer.Deserialize<List<string>>(texto);
if (vuelta != null)
    Console.WriteLine(vuelta.Count);
~~~

Después de comprobar solo esta transformación, pasa a guardar y recuperar el archivo en procesos separados.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

El ejemplo separa guardar y leer para comprobar que el dato quedó en el archivo y no solo en la memoria del primer proceso. Predice qué ocurrirá al intentar leer antes de guardar.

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
dotnet run -- guardar
dotnet run -- leer
```

Ejecuta primero guardar. Solo si informa éxito ejecuta leer. Los dos guiones `--` separan las opciones de dotnet de los argumentos enviados a tu programa; así la misma instrucción de código recibe guardar en una ejecución y leer en otra. No necesitas usar operadores especiales de shell.

<details>
<summary>Comprueba después de predecir</summary>

Resultado esperado:

```text
Tareas guardadas
Leer: pendiente
```

</details>

Si necesitas crear un archivo sin reemplazar otro, usa una ruta nueva. En la evaluación recibirás este recurso auxiliar: `using (var destino = new FileStream("copia.json", FileMode.CreateNew)) JsonSerializer.Serialize(destino, tareas);`. `FileStream` abre el archivo como flujo; `FileMode.CreateNew` exige que no exista; `using` lo cierra al terminar y la serialización que recibe un flujo escribe allí. Prueba solo con dos nombres ficticios en carpetas vacías; si repites, se produce IOException y el contenido anterior se conserva. Todavía no necesitas dominar otros modos ni concurrencia. Esta línea se proporciona para que la evaluación se concentre en conservar datos, no en construir mecanismos de almacenamiento complejos.

## ¿Cuándo usarlo?

Para ejercicios y herramientas locales con pocos datos. Más adelante, agrega validación de campos, manejo de errores de disco y una estrategia para no sobrescribir datos válidos con una escritura incompleta.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Guarda una tarea «Bajar» pendiente y recupera en otro proceso. | Genera un archivo nuevo de práctica y recupera título y estado en otro proceso. |
| Intermedio | Guarda tres tareas («Leer», false), («Probar», true), («Cerrar», false) en archivo ficticio nuevo; reabre y compara las tres. | Se recuperan los tres registros con sus estados; compara cantidad y campos con datos originales. |
| Difícil | En carpeta desechable separa caso válido con [{ "Titulo":"Leer","Hecha":false }] en archivo de práctica, archivo inexistente y JSON malformado con { sin cierre; registra código de salida y confirma que lectura fallida no sobrescribe el archivo fuente. | Registra salida y código para los tres casos; demuestra que ningún fallo de lectura reemplaza la fuente. |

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
- **24 h:** Guarda tarea «Revisar» pendiente en prueba nueva y recupérala desde otro proceso.
- **7 días:** Guarda «Abrir» hecha, «Cerrar» pendiente, «Enviar» pendiente; compara tres campos y estados después de reabrir.
- **30 días:** Prueba lectura de JSON correcto, ausente y {. Registra mensaje/código de salida y demuestra que el archivo roto conserva sus bytes.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 10](10-prueba-reglas-del-programa.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../evaluaciones/EVALUACIONES.md#evaluacion-2).
