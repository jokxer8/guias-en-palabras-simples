# 04 · Organiza datos con colecciones, tipos y LINQ

[← Capítulo 03](03-trabaja-con-texto-fechas-y-cultura.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Entiende la memoria, GC y JIT

Una biblioteca quiere identificar las estanterías que necesitan reposición. Las cantidades ya están en memoria. En vez de imprimir todos los números, construiremos una consulta que seleccione solo las cantidades pequeñas y las recorra.

## Las piezas que vas a usar

- Una **colección** reúne elementos. `List<int>` es una lista que contiene enteros; los signos `< >` indican qué tipo de dato admite, no comparaciones en ese lugar. `using System.Collections.Generic;` permite emplear List.
- `new List<int> { 8, 2, 5, 0 }` crea una lista con cuatro valores iniciales; aquí las llaves contienen los valores y las comas los separan.
- `var` deja que el compilador deduzca el tipo de la variable mediante lo asignado. No equivale a cambiar de tipo libremente.
- LINQ permite expresar consultas con C#. `using System.Linq;` habilita los métodos de consulta.
- `Where` filtra elementos sin cambiar la lista de origen; `cantidad => cantidad < 5` es una función pequeña llamada expresión lambda. A la izquierda de la flecha `=>` está el nombre del elemento recibido; a la derecha, la condición. El signo menor `<` aquí compara dos valores y responde verdadero o falso. La consulta no se ejecuta inmediatamente: la enumeramos con foreach.
- `OrderBy(cantidad => cantidad)` prepara el orden ascendente. El punto encadena métodos, los paréntesis guardan la expresión que entregamos. 
- `foreach (int cantidad in pendientes)` recorre cada entero de la consulta; `in` separa la variable de la colección recorrida. Cada vuelta ejecuta el bloque entre llaves. `Count()` obtiene el número de elementos que devuelve la consulta. 
- Las palabras `using`, `class`, `static`, `void`, `Main()`, `int`, `=`, `;`, comillas, paréntesis y Console.WriteLine ya se explicaron en los capítulos anteriores.

### ¿Por qué?

Una colección evita declarar una variable separada por cada estante. Una consulta expresa la regla de selección en un solo lugar.

### ¿Para qué?

Para recuperar datos de una lista local sin borrar sus elementos.

### ¿Cómo?

Crea otro proyecto de consola .NET Framework 4.8. Escribe en Program.cs. Antes de ejecutar, identifica qué valores cumplen estrictamente la condición menor que 5. No se utiliza base de datos ni EF.

~~~csharp
using System;
using System.Collections.Generic;
using System.Linq;

class Program
{
    static void Main()
    {
        var cantidades = new List<int> { 8, 2, 5, 0 };
        var pendientes = cantidades.Where(cantidad => cantidad < 5)
                                   .OrderBy(cantidad => cantidad);
        foreach (int cantidad in pendientes)
        {
            Console.WriteLine(cantidad);
        }
        Console.WriteLine("Pendientes: " + pendientes.Count());
    }
}
~~~

Compila y ejecuta. Esperamos:

~~~text
0
2
Pendientes: 2
~~~

El cinco no cumple la condición y el ocho tampoco. El recuento deriva de la consulta, no de cuántas variables hay escritas. Count() vuelve a enumerar la consulta; no modifica el origen. Si cambias la lista después de construir la consulta pero antes de recorrerla, la nueva enumeración observa los valores actuales. Cambia la condición a menor que 1: solo debe aparecer el cero. Si hay un diagnóstico de que Where no se encuentra, revisa el using System.Linq y las referencias de .NET Framework, en lugar de instalar EF.

![Recorrido: Lista de cantidades, Filtro LINQ, Recorrido.](../assets/mapa-04.svg)

### ¿Cuándo usarlo?

Para filtrar, ordenar y examinar resultados de colecciones de memoria. Consultar a una base de datos usa otro proveedor LINQ, que veremos en la guía EF6; no todos los métodos locales se traducen a SQL.

### Práctica

Una despensa contiene cantidades 12, 3, 8, 1 y 5. Escribe una consulta que muestre en orden ascendente las cantidades menores que 6 y su recuento. Modifica el límite a 1 para verificar que el resultado queda vacío. Explica cómo distinguir lista original y consulta.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Los resultados son esperados, no pruebas ejecutadas.

Fuentes: [Introducción a LINQ](https://learn.microsoft.com/en-us/dotnet/csharp/linq/) · [List<T>](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.list-1?view=netframework-4.8) · [Where](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.where?view=netframework-4.8).

[← Capítulo 03](03-trabaja-con-texto-fechas-y-cultura.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Entiende la memoria, GC y JIT
