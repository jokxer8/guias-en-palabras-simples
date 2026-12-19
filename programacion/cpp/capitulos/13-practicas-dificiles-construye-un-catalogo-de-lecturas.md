# 13 · Prácticas difíciles: construye un catálogo de lecturas

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

El título describe el libro; el ID señala exactamente cuál registro cambiar. Valida primero lo que llegó, modifica el ID solicitado solo si existe y escribe el resultado en otra ruta. Diseña una prueba donde dos títulos coincidan y otra donde coincidan los IDs: solo una debe rechazarse al cargar.

## ¿Por qué?
El catálogo distingue libros por identificador. Un título repetido no es un error; repetir el identificador sí.

## ¿Para qué?
Carga registros con ID y título, modifica solo el ID indicado y escribe la copia candidata. Rechaza datos incompletos, IDs repetidos y ausentes antes de guardar.

## ¿Cómo?

![Recorrido: Leer registros, Cambiar por ID, Verificar la copia](../assets/13-recorrido.svg)

### Dos libros con el mismo título

Con 7 y 8 llamados Río, cambia solo 8 a Río revisado. Buscar 99 devuelve ausente y no crea un registro nuevo.

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
El candidato se escribe en una carpeta de prueba, nunca en el original. El orden de salida es por ID, no por llegada. En un proyecto real, abre explícitamente tu archivo fuente y comprueba ese resultado antes de llamar a cargar.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Anterior](12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md) · [Volver a Programación](../../README.md)
