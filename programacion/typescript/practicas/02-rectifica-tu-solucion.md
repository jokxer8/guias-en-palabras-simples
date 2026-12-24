# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-y-tipos-basicos.md) · [Pistas](02-pistas.md)

~~~typescript
const cantidad: number = 5;
const precio: number = 8;
const producto: string = "Carpeta";
const disponible: boolean = false;
const total: number = cantidad * precio;
console.log(producto, total, disponible);
~~~
Sale `Carpeta 40 false`. Al editar cantidad a 2, sale `Carpeta 16 false`. El precio `"8"` es texto: el tipo number no lo acepta. Corrige a `8` antes de ejecutar.

Compara con tu resultado y explica por escrito por qué cambia. Corrige solo lo necesario.
