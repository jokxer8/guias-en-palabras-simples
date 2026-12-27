# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-y-tipos-basicos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`const precio:number=7; const cantidad:number=4;` y `precio*cantidad` producen 28; nombre string, disponibilidad boolean.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Total 28 y luego 10; multiplicar cada cantidad por su precio y sumar.

**Diagnóstico orientativo:** Una suma da «36» en lugar de 9: comprueba tipos y evita convertir por afirmación; prueba números 3 y 6.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
