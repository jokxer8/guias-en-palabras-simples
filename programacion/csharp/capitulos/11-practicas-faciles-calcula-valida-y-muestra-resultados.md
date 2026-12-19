# 11 · Prácticas fáciles: calcula, valida y muestra resultados

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-prueba-reglas-del-programa.md) · [Siguiente →](12-practicas-intermedias-combina-listas-clases-y-archivos.md)

![Texto → conversión → regla → prueba](../assets/11-recorrido.svg)

## Antes de seguir

Primero recupera la distinción del capítulo de `TryParse`: convertir texto no te dice si el número cumple el mínimo. En el segundo reto identifica la tarea por ID, no por su nombre. Escribe un caso para cada decisión y explica qué salida demuestra que funciona antes de mirar la solución.

## ¿Por qué?
Validar texto y calcular son tareas diferentes; dividirlas hace visible el error.

## ¿Para qué?
Repasar los fundamentos con resultados que puedas comparar.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### S1 · Mínimo de despacho
Lee las cantidades de ejemplo "19", "20", "21" y "abc" con `int.TryParse`. Muestra «Despachar» si se llega a 20 y «Esperar» cuando no llega; rechaza valores negativos.

### S2 · Guarda tres tareas
Crea objetos `Tarea` con ID, título y estado; ponlos en una lista, construye un diccionario por ID, filtra las pendientes mediante LINQ y guarda la lista en JSON en una carpeta de práctica. Reabre el archivo.

## ¿Cuándo usarlo?
Cuando construyes tu primer programa pequeño sin copiar uno entero.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md) · [Índice](README.md)

[Microsoft: LINQ en C#](https://learn.microsoft.com/es-es/dotnet/csharp/fundamentals/statements/linq) · [JSON en .NET](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/how-to)
