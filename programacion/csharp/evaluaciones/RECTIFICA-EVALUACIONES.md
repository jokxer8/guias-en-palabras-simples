# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

<a id="evaluacion-1"></a>

## Módulo 1 · Una colecta de libros

[Regresa al encargo](EVALUACIONES.md#evaluacion-1).

**Resolución razonada:** TryParse decide conversión, después if verifica 0 ≤ recogidas ≤ 12. El método devuelve meta-recogidas: 12 con 0, 0 con 12; 13 y -1 rechazados por rango; abc y vacío por conversión. foreach suma los dos true; presenta 2 de 4, total obtenido de Length. Distingue error de regla y de texto. Arreglo vacío produce 0 de 0 y solo false produce 0 de 1. Si mutas <=12 a <12, el caso exacto falla; si incrementas sin if, el arreglo de solo false descubre la omisión.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

<a id="evaluacion-2"></a>

## Módulo 2 · Un préstamo de material

[Regresa al encargo](EVALUACIONES.md#evaluacion-2).

**Resolución razonada:** la vista es X4, X3, X1, X5. X4 y X3 comparten prioridad 1 y Agenda precede a Lápiz; X1 y X5 empatan incluso en título y conservan su orden de llegada. X2 no aparece, pero permanece en los datos. La lista y el diccionario recuperados deben conservar cinco materiales y tres duraciones, incluida X1 con cero. No cambies un ausente a cero.

Una posible solución del núcleo, en un proyecto de consola nuevo. Las dos rutas de persistencia se crean en carpeta vacía; ejecuta una vez para guardar y otra con `dotnet run -- leer`. La ejecución en .NET de esta nueva variante permanece pendiente.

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
    foreach (var m in pendientes) Console.WriteLine(m.Id);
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
| Sin ThenBy | X3 precede indebidamente a X4, pese al empate. |
| Clave por título | Los tres Cuaderno chocan; se sobrescriben, descartan o generan excepción. |
| Duración ausente como 0 | X4 parece equivalente a X1 aunque no existe una duración. |
| Sin filtro de estado | X2 aparece en la vista aunque fue entregado. |
| Borrar entregadas de la lista | Fuente pierde X2; relectura ya no tiene los cinco IDs. |

Para diagnosticar un orden incorrecto, conserva el arreglo inicial, compara primero el filtro y luego cada pareja empatada. Corrige la primera regla que incumple. Para los datos persistentes, compara cada campo de los cinco registros después de cerrar y volver a abrir el programa; no basta que la consola diga guardado. Prueba con un JSON roto en una copia, no sobre la evidencia original. Si haces una segunda variante, cambia solo la prioridad X5 a 0 y conserva el conjunto completo.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

<a id="evaluacion-3"></a>

## Módulo 3 · Gestor de solicitudes de taller

[Regresa al encargo](EVALUACIONES.md#evaluacion-3).

**Resolución razonada:** ID 21 permanece false, 22 cambia a true y 23 permanece true. 99 no escribe. Vacío y roto fallan lectura, repetición falla regla de datos. Lista [] es válida sin tareas, pero no contiene ID 22. ID 0 y título compuesto de espacios incumplen reglas. El candidato que contiene «conservar» debe quedarse byte a byte idéntico. Para implementar, adapta los métodos Leer y Completar de la [solución del capítulo 13](../practicas/13-rectifica-tu-solucion.md) a los tres IDs nuevos, lee fuente.json, y usa CreateNew con candidato.json únicamente si Completar devolvió true. Captura JsonException, InvalidDataException e IOException en la consola y no sustituyas datos por listas vacías al fallar. No certifica escrituras concurrentes ni producción.

| Copia de regla deliberadamente deficiente | Qué detecta la omisión |
|---|---|
| Busca primera coincidencia por título Solicitud | ID21 cambia indebidamente o ID22 sigue en false |
| Omite validación de ID único | Permite dos entradas con ID21; resultado ambiguo |
| Omite comprobación de título | Permite título formado por espacios |
| Escribe antes de buscar el ID | 99 crea candidato cuando no debe |
| Reemplaza con WriteAllText en vez de CreateNew | candidato previo pierde «conservar» |

Compara las dos listas y cada campo, no solo el contador. Si aparece un candidato después de un fallo, vuelve a separar lectura, validación, búsqueda y escritura. Repite con otros IDs ya definidos por el enunciado del siguiente caso.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.
