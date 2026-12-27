# 04 · Organiza datos con colecciones, tipos y LINQ

[← Capítulo 03](03-trabaja-con-texto-fechas-y-cultura.md)

Una biblioteca quiere identificar las estanterías que necesitan reposición. Las cantidades ya están en memoria. En vez de imprimir todos los números, construiremos una consulta que seleccione solo las cantidades pequeñas y las recorra.


### Antes de continuar

**Requisitos:** Proyecto aislado en Windows con .NET Framework 4.8, referencias de desarrollo y el editor indicado en 01–02; un SDK .NET moderno no sustituye esta prueba.

**Recupera sin mirar:** Recuerda tipo numérico, método y formato. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** LINQ produce consultas; materializar en lista separada permite contar resultados.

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

## Del ejemplo a una hipótesis

**Predice primero:** Predice cuáles datos menores que 5 permanecerán al filtrar y si la lista original cambia. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

### ¿Cuándo usarlo?

Para filtrar, ordenar y examinar resultados de colecciones de memoria. Consultar a una base de datos usa otro proveedor LINQ, que veremos en la guía EF6; no todos los métodos locales se traducen a SQL.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Filtra [4,1,7] con regla >3 y orden ascendente; cuenta.

**Aceptación:** Entrega consulta ordenada, recuento y comparación con lista original.

#### 2 · Intermedia — transferencia

Una despensa contiene cantidades 12, 3, 8, 1 y 5. Escribe una consulta que muestre en orden ascendente las cantidades menores que 6 y su recuento. Modifica el límite a 1 para verificar que el resultado queda vacío. Explica cómo distinguir lista original y consulta.

**Aceptación:** Coteja consulta y recuento con ambos límites, explicando por qué la lista original no cambia.

#### 3 · Difícil — creación y diagnóstico

Un lote [8,2,8,0,1] pide menores o iguales a 2 ordenados; luego límite -1; justifica lista original.

**Incidencia sin causa revelada:** Se imprime lista original en vez de consulta. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Verifica conjunto y recuento para los dos umbrales, incluido resultado vacío; explica el error de recorrer la lista original.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Filtra [9,2,5,2] por <=5 y ordena; compara duplicados y recuento cuando límite es 1. Explica por qué ordenar no elimina repetidos.
- **7 días:** Lista [4,2,4,7]; filtra hasta 4, ordena y cuenta. Distingue posición de valor para los dos 4.
- **30 días:** Un reporte elimina duplicados al ordenar y muestra 2,4 en lugar de mantener ambos 4. Identifica la operación extra indebida y prueba la cantidad correcta.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-04).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1) desde esa fecha. No empiezan al leer una lección previa.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Los resultados son esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Introducción a LINQ](https://learn.microsoft.com/en-us/dotnet/csharp/linq/) · [List<T>](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.list-1?view=netframework-4.8) · [Where](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.where?view=netframework-4.8).

[← Capítulo 03](03-trabaja-con-texto-fechas-y-cultura.md)

## Antes de continuar: evaluación del módulo 1

Acabas de practicar List, Where, OrderBy y Count. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](04-organiza-datos-con-colecciones-tipos-y-linq.md) y repite la [recuperación del módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).

**Siguiente:** [Siguiente · capítulo 05](05-entiende-memoria-gc-y-jit.md) cuando hayas terminado las prácticas.
