# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-arrays-tuplas-y-literales.md) · [Pistas](03-pistas.md)

~~~typescript
const cantidades: number[] = [3, 2, 7];
const ficha: readonly [string, number] = ["Carpeta", 5];
const estado: "nuevo" = "nuevo";
console.log(cantidades[1]);
console.log(cantidades[0] + cantidades[1] + cantidades[2]);
console.log(ficha[0], ficha[1], estado);
~~~

Esperas 2, 12 y `Carpeta 5 nuevo`. Si cambias 7 por 0 el total será 5.

Compara con tu predicción y corrige solo lo necesario.
