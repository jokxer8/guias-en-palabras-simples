# 05 · Entiende la memoria, GC y JIT

[← Capítulo 04](04-organiza-datos-con-colecciones-tipos-y-linq.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Lee archivos, rutas y ZIP

Imagina dos notas que indican la misma caja de materiales. Si tiras una nota, todavía puedes abrir la caja con la otra. En un programa, las referencias se comportan de forma parecida. Aprenderás cómo una lista puede seguir accesible aunque deje de estar asociada a una variable y qué funciones cumplen CLR, JIT y GC.

## Las piezas que vas a usar

- El compilador de C# produce lenguaje intermedio (CIL) y metadatos. El CLR administra la ejecución. El compilador JIT (justo a tiempo) traduce métodos de CIL a instrucciones nativas cuando se necesitan, en la ejecución habitual. Eso no es lo mismo que liberar objetos.
- La **pila** de ejecución organiza las llamadas y sus datos locales según el runtime; el **montón administrado** contiene objetos como listas. No supongas que todo valor reside siempre en la pila: el compilador y el CLR pueden cambiar la ubicación efectiva.
- Una **referencia** permite llegar a un objeto. Asignar una lista a otra variable copia su referencia, no sus elementos. `null` indica que esa variable no apunta a objeto alguno. `new` crea otro objeto.
- El recolector de basura (**GC**) identifica objetos ya no alcanzables desde referencias activas y recupera su espacio cuando corresponde. Que una variable pase a null no obliga al GC a ejecutarse. Sus generaciones agrupan objetos por su supervivencia para decidir qué examinar; no necesitas forzar una recolección.
- En el capítulo 04 conociste List y sus métodos. `List<string>` admite textos; Add agrega un elemento y Count (sin paréntesis, porque es propiedad) devuelve la cantidad almacenada. Las llaves inicializan la lista; el punto accede a un miembro y el punto y coma termina una instrucción.

### ¿Por qué?

Al diagnosticar una aplicación, conviene comprender qué mantiene viva una estructura antes de atribuir errores a la recolección.

### ¿Para qué?

Para comprobar cómo dos referencias comparten una lista y separar ejecución del programa y administración de memoria.

### ¿Cómo?

En un proyecto nuevo de consola .NET Framework 4.8, escribe Program.cs. Antes de ejecutar, predice las cantidades de las dos salidas. No medirás memoria ni obligarás al GC a intervenir.

~~~csharp
using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        var principal = new List<string> { "Lápiz", "Papel" };
        var segunda = principal;
        segunda.Add("Regla");
        Console.WriteLine(principal.Count);
        principal = null;
        Console.WriteLine(segunda.Count);
    }
}
~~~

Esperamos:

~~~text
3
3
~~~

Primero la lista nace con dos elementos; después dos variables alcanzan el mismo objeto. Add modifica esa lista y la primera variable observa el cambio. Asignar null elimina solo su referencia, no el objeto. El último Count funciona mediante segunda. Si intentaras acceder a principal.Count después de null, se produciría NullReferenceException; no confundas esto con el GC. La salida comprueba un comportamiento de referencias, no un instante de recolección ni una medición JIT.

![Código y método → Referencia al objeto → GC: alcance](../assets/mapa-05.svg)

### ¿Cuándo usarlo?

Cuando investigues por qué un objeto sigue disponible, distinguiendo la memoria administrada de recursos externos como archivos abiertos. Un objeto sin referencias alcanzables puede recuperarse, pero no sabes en qué momento. No uses GC.Collect para «mejorar» un programa sin una medición justificada.

### Práctica

Una lista contiene «Rojo». Crea una segunda referencia a esa lista y después asigna null a la primera. Agrega «Azul» por medio de la segunda y escribe su recuento. Antes de ejecutar, dibuja las referencias y predice el resultado. Explica qué ocurriría si la segunda referencia también dejara de alcanzar la lista.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas, no pruebas ejecutadas.

Fuentes: [Recolección de memoria](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) · [Proceso de ejecución administrada](https://learn.microsoft.com/en-us/dotnet/standard/managed-execution-process).

[← Capítulo 04](04-organiza-datos-con-colecciones-tipos-y-linq.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Lee archivos, rutas y ZIP
