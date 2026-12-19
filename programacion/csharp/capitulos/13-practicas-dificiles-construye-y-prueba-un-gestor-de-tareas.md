# 13 · Prácticas difíciles: construye y prueba un gestor de tareas

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

Antes de diseñar el gestor, define tres verificaciones separadas: entrada válida sin IDs repetidos, cambio limitado al ID pedido y lectura de la copia candidata. Si falla la primera o no encuentras el ID, escribe qué archivos deben quedar intactos; ese resultado también es una prueba.

## ¿Por qué?
Un gestor local debe distinguir dos tareas con igual título. Un archivo dañado no es una lista nueva vacía.

## ¿Para qué?
Carga una lista JSON, valida cada ID y actualiza solo el indicado. Escribe y vuelve a leer una copia candidata. No sobrescribas el archivo de entrada si falla la lectura o si el ID no está.

## ¿Cómo?

![Recorrido: Leer JSON, Completar por ID, Leer la copia](../assets/13-recorrido.svg)

### Tareas con el mismo título

Al completar el ID 8, el ID 7 sigue pendiente aunque ambos se llamen Revisar. [] es una lista válida sin elementos; un archivo de cero bytes, JSON roto e IDs repetidos se rechazan.

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
Usa .NET 8 o posterior en una carpeta de prueba vacía. CreateNew no sobrescribe un candidato previo. El ejemplo no implementa escrituras simultáneas ni sustituye el archivo real.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Referencia oficial](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/deserialization)

[Anterior](12-practicas-intermedias-combina-listas-clases-y-archivos.md) · [Volver a Programación](../../README.md)
