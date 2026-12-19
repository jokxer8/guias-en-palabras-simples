# 12 · Prácticas intermedias: combina listas, clases y archivos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-practicas-faciles-calcula-valida-y-muestra-resultados.md) · Siguiente: capítulo 13 en el [Plan Maestro](../PLAN-MAESTRO.md)

![Abre una copia JSON → valida el ID → actualiza o rechaza → relee](../assets/12-recorrido.svg)

## Antes de seguir

Una lista JSON vacía `[]` es un dato válido; un archivo sin contenido no representa esa lista. Dibuja tres pasos separados: leer, validar y decidir si escribes. Para cada entrada del reto, predice en qué paso se detiene o qué dato único debería cambiar.

## ¿Por qué?
Que un archivo se pueda leer no significa que sus datos respeten tus reglas.

## ¿Para qué?
Cambiar una colección persistente sin convertir un error en datos perdidos.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### S3 · Marca completa una tarea
Lee una copia de prueba con tareas (1, Revisar, pendiente), (2, Enviar, hecha), (3, Revisar, pendiente). Cambia solo ID 3. Si ID 99 no aparece, informa y no reescribas el archivo.

### S4 · Distingue un archivo vacío de una lista vacía
Ejecuta la lectura con `[]`, un archivo de cero bytes, `{` y un JSON con dos IDs iguales. El programa debe distinguir los casos sin crear un catálogo nuevo encima.

## ¿Cuándo usarlo?
Cuando un programa de consola debe editar y recuperar su estado.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md) · [Índice](README.md)

[Microsoft: LINQ en C#](https://learn.microsoft.com/es-es/dotnet/csharp/fundamentals/statements/linq) · [JSON en .NET](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/how-to)

[Siguiente: Prácticas difíciles: construye y prueba un gestor de tareas](13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md)
