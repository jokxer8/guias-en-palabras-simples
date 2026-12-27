# 05 · Entiende la memoria, GC y JIT

[← Capítulo 04](04-organiza-datos-con-colecciones-tipos-y-linq.md)

Imagina dos notas que indican la misma caja de materiales. Si tiras una nota, todavía puedes abrir la caja con la otra. En un programa, las referencias se comportan de forma parecida. Aprenderás cómo una lista puede seguir accesible aunque deje de estar asociada a una variable y qué funciones cumplen CLR, JIT y GC.


### Antes de continuar

**Requisitos:** Proyecto aislado en Windows con .NET Framework 4.8, referencias de desarrollo y el editor indicado en 01–02; un SDK .NET moderno no sustituye esta prueba.

**Recupera sin mirar:** Recuerda objetos, listas y referencias. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Una referencia alcanza un objeto; alias no copia; GC y JIT tienen funciones distintas.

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

## Del ejemplo a una hipótesis

**Predice primero:** Dos variables apuntan a una misma lista. Predice su recuento si una agrega un elemento. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando investigues por qué un objeto sigue disponible, distinguiendo la memoria administrada de recursos externos como archivos abiertos. Un objeto sin referencias alcanzables puede recuperarse, pero no sabes en qué momento. No uses GC.Collect para «mejorar» un programa sin una medición justificada.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Dibuja dos referencias a una lista con 1 elemento; añade un segundo por la otra.

**Aceptación:** Entrega diagrama de referencias y los recuentos observados; explica que alias no crea copia.

#### 2 · Intermedia — transferencia

Una lista contiene «Rojo». Crea una segunda referencia a esa lista y después asigna null a la primera. Agrega «Azul» por medio de la segunda y escribe su recuento. Antes de ejecutar, dibuja las referencias y predice el resultado. Explica qué ocurriría si la segunda referencia también dejara de alcanzar la lista.

**Aceptación:** Dibuja estado antes/después de asignar null y comprueba acceso por segunda referencia; no atribuyas momento de GC.

#### 3 · Difícil — creación y diagnóstico

Crea dos listas independientes y alias de primera; agrega 3 por alias y asigna null a referencia inicial; compara recuentos.

**Incidencia sin causa revelada:** Se afirma que null libera memoria inmediatamente. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Compara recuentos de dos listas y alias tras cambios; distingue alcanzabilidad, liberación no garantizada y función del JIT.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Una lista [1], alias y lista independiente [9]. Añade 2 por alias; haz inicial null. Predice recuentos y accesibilidad.
- **7 días:** resuelve la recuperación de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2), indicando qué parte aplica a Referencias, alias, alcance, GC y JIT.
- **30 días:** completa la transferencia de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Recolección de memoria](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals) · [Proceso de ejecución administrada](https://learn.microsoft.com/en-us/dotnet/standard/managed-execution-process).

[← Capítulo 04](04-organiza-datos-con-colecciones-tipos-y-linq.md)

**Siguiente:** [Siguiente · capítulo 06](06-lee-archivos-rutas-y-zip.md) cuando hayas terminado las prácticas.
