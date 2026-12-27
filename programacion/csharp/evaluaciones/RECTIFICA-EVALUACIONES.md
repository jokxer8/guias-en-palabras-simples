# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

<a id="evaluacion-1"></a>

## Módulo 1 · Una colecta de libros

[Regresa al encargo](EVALUACIONES.md#evaluacion-1).

**Resolución razonada:** TryParse decide conversión, después if verifica 0 ≤ recogidas ≤ 12. El método devuelve meta-recogidas: 12 con 0, 7 con 5, 0 con 12; 13 y -1 rechazados por rango; abc y vacío por conversión. foreach suma los dos true; presenta 2 de 4, total obtenido de Length. Distingue error de regla y de texto. Arreglo vacío produce 0 de 0 y solo false produce 0 de 1. Una regla que acepta únicamente 0 y 12 supera los dos extremos, pero rechaza indebidamente 5. Si mutas <=12 a <12, el caso exacto falla; si incrementas sin if, el arreglo de solo false descubre la omisión. En el segundo conjunto (meta 9), el valor interior 4 deja 5 por recoger: el criterio de extremos vuelve a fallar.

Este modelo combina los métodos y bucles ya aprendidos; no requiere un concepto posterior a capítulo 05. Trabaja en un proyecto de consola de práctica.

~~~csharp
using System;

int meta = 12;
Console.WriteLine("Cuántos libros recogiste?");
string? entrada = Console.ReadLine();
if (!int.TryParse(entrada, out int cantidad))
    Console.WriteLine("Entrada no entera.");
else if (cantidad < 0 || cantidad > meta)
    Console.WriteLine("Cantidad fuera de rango.");
else
    Console.WriteLine($"Faltan: {Faltan(meta, cantidad)}");

bool[] revisiones = { true, false, true, false };
Console.WriteLine($"Revisados: {Contar(revisiones)} de {revisiones.Length}");

static int Faltan(int meta, int recogidas)
{
    return meta - recogidas;
}

static int Contar(bool[] estados)
{
    int contador = 0;
    foreach (bool estado in estados)
        if (estado) contador++;
    return contador;
}
~~~

Pasa 5 como entrada: la resta es independiente de mostrar el texto, por eso obtienes los siete pendientes. El bloque que cuenta las revisiones es otro apartado y se ejecuta aunque la cantidad haya sido rechazada; no significa que se aceptó la entrada. Cambia el arreglo a `{ }` y después a `{ false }` en copias de práctica; conserva el mismo método. En el segundo encargo, modifica meta a 9 y las revisiones; no reutilices las expectativas del primer caso. El modelo es una rectificación documental, con ejecución .NET pendiente.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

<a id="evaluacion-2"></a>

## Módulo 2 · Un préstamo de material

[Regresa al encargo](EVALUACIONES.md#evaluacion-2).

**Resolución razonada:** en el conjunto original, la vista es X4, X3, X1, X5. X4 y X3 comparten prioridad 1 y Agenda precede a Lápiz; X1 y X5 empatan incluso en título y conservan su orden de llegada. En el segundo conjunto (fuente X5, X2, X3, X4, X1), la vista es X4, X3, X5, X1. Si se añade el ID como tercer criterio ordinal, el original todavía parece correcto, pero el segundo devuelve X4, X3, X1, X5: incumple estabilidad. X2 no aparece, pero permanece en los datos. La lista y el diccionario recuperados deben conservar cinco materiales y tres duraciones, incluida X1 con cero. No cambies un ausente a cero.

Una posible solución del núcleo, en un proyecto de consola nuevo. Las dos rutas de persistencia se crean en carpeta vacía; ejecuta una vez para guardar y otra con `dotnet run -- leer`. La ejecución en .NET de esta nueva variante permanece pendiente. Para el segundo conjunto, intercambia únicamente el primer y último constructor de la lista inicial; no cambies el diccionario ni la cadena LINQ. Repite en una carpeta nueva de práctica. Para el caso de todos entregados, utiliza otra carpeta y cambia los cinco estados iniciales a true.

~~~csharp
using System.Text.Json;

if (args is ["leer"])
{
    try
    {
        var materiales = JsonSerializer.Deserialize<List<Material>>(File.ReadAllText("materiales.json"))
            ?? throw new JsonException("Lista ausente");
        var horas = JsonSerializer.Deserialize<Dictionary<string, int>>(File.ReadAllText("duraciones.json"))
            ?? throw new JsonException("Diccionario ausente");
        Mostrar(materiales, horas);
    }
    catch (JsonException) { Console.WriteLine("JSON no válido"); }
    catch (IOException) { Console.WriteLine("No se pudo leer"); }
}
else
{
    var materiales = new List<Material> {
        new("X1","Cuaderno",2,false), new("X2","Cuaderno",1,true),
        new("X3","Lápiz",1,false), new("X4","Agenda",1,false),
        new("X5","Cuaderno",2,false)
    };
    var horas = new Dictionary<string,int> { ["X1"]=0, ["X3"]=8, ["X5"]=5 };
    Mostrar(materiales, horas);
    // Solo archivos nuevos; conserva los anteriores si ya existen.
    using (var destino = new FileStream("materiales.json", FileMode.CreateNew))
        JsonSerializer.Serialize(destino, materiales);
    using (var destino = new FileStream("duraciones.json", FileMode.CreateNew))
        JsonSerializer.Serialize(destino, horas);
}
static void Mostrar(List<Material> materiales, Dictionary<string,int> horas)
{
    var pendientes = materiales.Where(m => !m.Entregado)
        .OrderBy(m => m.Prioridad).ThenBy(m => m.Titulo, StringComparer.Ordinal).ToList();
    Console.WriteLine("Pendientes:");
    if (pendientes.Count == 0) Console.WriteLine("Sin pendientes");
    foreach (var m in pendientes) Console.WriteLine(m.Id);
    Console.WriteLine("Origen:");
    foreach (var m in materiales)
    {
        if (horas.TryGetValue(m.Id, out int h)) Console.WriteLine($"{m.Id}: {h}");
        else Console.WriteLine($"{m.Id}: sin registro");
        Console.WriteLine($"{m.Titulo}; {m.Prioridad}; {m.Entregado}");
    }
}
record Material(string Id, string Titulo, int Prioridad, bool Entregado);
~~~

| Regla omitida | Consecuencia observable |
|---|---|
| Sin ThenBy | X3 precede indebidamente a X4, pese al empate; el conjunto original detecta la omisión. |
| Con un ThenBy adicional por ID ordinal | El conjunto original no detecta el error; el segundo devuelve X1 antes que X5 en el empate exacto. |
| Clave por título | Los tres Cuaderno chocan; se sobrescriben, descartan o generan excepción. |
| Duración ausente como 0 | X4 parece equivalente a X1 aunque no existe una duración. |
| Sin filtro de estado | X2 aparece en la vista aunque fue entregado. |
| Borrar entregadas de la lista | Fuente pierde X2; relectura ya no tiene los cinco IDs. |

Para diagnosticar un orden incorrecto, conserva el arreglo inicial, compara primero el filtro y luego cada pareja empatada. Corrige la primera regla que incumple. Para los datos persistentes, compara cada campo de los cinco registros después de cerrar y volver a abrir el programa; no basta que la consola diga guardado. Prueba con un JSON roto en una copia, no sobre la evidencia original. En la segunda oportunidad P2, P3, P1, P4, la vista correcta es P3, P2, P1; si se utiliza el ID como criterio adicional, el orden incorrecto es P3, P1, P2. Comprueba también que ninguna modificación de la vista cambie el orden de la fuente.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

<a id="evaluacion-3"></a>

## Módulo 3 · Gestor de solicitudes de taller

[Regresa al encargo](EVALUACIONES.md#evaluacion-3).

**Resolución razonada:** ID 21 permanece false, 22 cambia a true y 23 permanece true. El estado correcto tras relectura es (21, Solicitud, false), (22, Solicitud, true), (23, Entrega, true), en ese mismo orden; la fuente conserva exactamente el contenido original. 99 no escribe. Vacío y roto fallan lectura, repetición falla regla de datos. Lista [] es válida sin tareas, pero no contiene ID 22. ID 0 y título compuesto de espacios incumplen reglas. El candidato que contiene «conservar» debe quedarse byte a byte idéntico. Para implementar, adapta los métodos Leer y Completar de la [solución del capítulo 13](../practicas/13-rectifica-tu-solucion.md) a los tres IDs nuevos, lee fuente.json, y usa CreateNew con candidato.json únicamente si Completar devolvió true. Captura JsonException, InvalidDataException e IOException en la consola y no sustituyas datos por listas vacías al fallar. No certifica escrituras concurrentes ni producción.

| Copia de regla deliberadamente deficiente | Qué detecta la omisión |
|---|---|
| Busca primera coincidencia o todas las coincidencias por título Solicitud | ID21 cambia indebidamente o ID22 sigue en false; incluso si ambos quedan true, falla porque 21 debía permanecer false |
| Omite validación de ID único | Permite dos entradas con ID21; resultado ambiguo |
| Omite comprobación de título | Permite título formado por espacios |
| Escribe antes de buscar el ID | 99 crea candidato cuando no debe |
| Reemplaza con WriteAllText en vez de CreateNew | candidato previo pierde «conservar» |

### Un modelo completo para comprobar el cambio único

Usa el proyecto de consola y la preparación del capítulo 13. Guarda en una carpeta de práctica la fuente ficticia exacta del encargo con el nombre fuente.json. Conserva una copia de su contenido antes de ejecutar. `args.Length` mide cuántos argumentos recibió el programa; `args[0]` selecciona el primero solo cuando existe. La comprobación inicial combina la validación del número de argumentos con TryParse (capítulo 03). Las otras piezas son las funciones Leer y Completar que se prepararon en el capítulo 13.

~~~csharp
using System.Text.Json;

if (args.Length != 1 || !int.TryParse(args[0], out int id))
{
    Console.WriteLine("Indica un ID entero.");
    return 2;
}

try
{
    var tareas = Leer("fuente.json");
    if (!Completar(tareas, id))
    {
        Console.WriteLine("ID ausente; no se crea candidato.");
        return 1;
    }

    using (var flujo = new FileStream("candidato.json", FileMode.CreateNew))
        JsonSerializer.Serialize(flujo, tareas);

    var vuelta = Leer("candidato.json");
    foreach (var tarea in vuelta)
        Console.WriteLine($"{tarea.Id}: {tarea.Titulo} - {tarea.Lista}");
    return 0;
}
catch (JsonException)
{
    Console.WriteLine("JSON no válido.");
    return 2;
}
catch (InvalidDataException)
{
    Console.WriteLine("Datos no válidos.");
    return 2;
}
catch (IOException)
{
    Console.WriteLine("No se pudo abrir o crear el archivo.");
    return 2;
}

static List<Tarea> Leer(string ruta)
{
    var lista = JsonSerializer.Deserialize<List<Tarea>>(File.ReadAllText(ruta))
        ?? throw new InvalidDataException("Se esperaba una lista");
    var ids = new HashSet<int>();
    foreach (var tarea in lista)
        if (tarea is null || tarea.Id <= 0 ||
            string.IsNullOrWhiteSpace(tarea.Titulo) || !ids.Add(tarea.Id))
            throw new InvalidDataException("Tarea inválida o ID repetido");
    return lista;
}

static bool Completar(List<Tarea> tareas, int id)
{
    var pos = tareas.FindIndex(t => t.Id == id);
    if (pos < 0) return false;
    tareas[pos] = tareas[pos] with { Lista = true };
    return true;
}

record Tarea(int Id, string Titulo, bool Lista);
~~~

Ejecuta `dotnet run -- 22` en la carpeta que tiene la fuente y el proyecto. Las tres líneas de salida esperadas son `21: Solicitud - False`, `22: Solicitud - True`, `23: Entrega - True`. Comprueba el JSON de salida, no solo la consola: cada ID, título, orden y estado; compara también los bytes de fuente.json antes y después. El código de salida 0 corresponde a la lectura satisfactoria del candidato; 1 indica ausencia del ID; 2 comunica otros rechazos. Prueba cada escenario en otra carpeta, con la fuente que corresponda. En el caso de candidato previo, compara también sus bytes antes y después: CreateNew no permite reemplazarlo.

Compara las dos listas y cada campo, no solo el contador. Si aparece un candidato después de un fallo de lectura o de ID ausente, vuelve a separar validación, búsqueda y escritura. Si falla el almacenamiento después de crear el candidato, la fuente sigue intacta, pero el nuevo candidato puede quedar incompleto: no lo declares válido. El modelo no promete persistencia transaccional, escritura concurrente ni recuperación ante corte eléctrico. Repite con otros IDs ya definidos en el enunciado. La ejecución .NET de este modelo permanece pendiente.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.
