# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-arrays-tuplas-y-literales.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Índices 0 y 2 devuelven 8 y 3.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

La suma inicial 10 pasa a 12, `ficha[0]` es Norte; asignar literal distinto debe diagnosticarse por compilador.

**Diagnóstico orientativo:** Se pide la segunda cantidad y aparece la tercera: revisa índice y longitud, no el tipo a ciegas.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
