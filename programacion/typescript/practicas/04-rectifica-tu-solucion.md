# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-condiciones-uniones-null-y-estrechamiento.md) · [Pistas](04-pistas.md)

~~~typescript
let distancia: number | string | null = 6;
if (typeof distancia === "number") {
    console.log(distancia * 2);
} else if (distancia === null) {
    console.log("Sin registro");
} else {
    console.log(distancia);
}
~~~

Al editar el valor inicial para cada caso, esperas 12, 0, "Sin registro" y "No recorrida".

Compara con tu predicción y corrige solo lo necesario.
