# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-y-tipos-basicos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
const precio: number = 7;
const cantidad: number = 4;
const nombre: string = "cinta";
const disponible: boolean = true;
const importe = precio * cantidad;
console.log(nombre, importe, disponible);
~~~
El importe es 28; el nombre y disponibilidad no participan en el cálculo. Una cadena no reemplaza número sin diagnóstico estático.

**Si tu intento falla:** El importe debe calcularse con variables, no con literal 28.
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

Compara ambas salidas del caso anterior con las tuyas y fundamenta la primera diferencia observada.

**Si tu intento falla:** La coerción JavaScript puede multiplicar "8", pero el tipo TypeScript debe rechazarlo; valida con tsc/Playground.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
let vasos: number = 3;
const precioVaso: number = 6;
const platos: number = 2;
const precioPlato: number = 5;
let subtotalVasos = vasos * precioVaso;
const subtotalPlatos = platos * precioPlato;
console.log(subtotalVasos, subtotalPlatos, subtotalVasos + subtotalPlatos);
vasos = 0;
subtotalVasos = vasos * precioVaso;
console.log(subtotalVasos, subtotalPlatos, subtotalVasos + subtotalPlatos);
~~~
Primera línea 18,10,28; segunda 0,10,10. La regla de cada subtotal no cambia. Si al pasar vasos a cero también cambian platos, revisa variables que intervienen.

**Diagnóstico orientativo:** Una suma da «36» en lugar de 9: comprueba si uno de los operandos llega como texto y no intentes ocultar el problema con una afirmación de tipo. Usa una prueba nueva con `const a: number = 3; const b: number = 6; console.log(a + b);`: devuelve 9. Cambia el valor de `a` a 0: devuelve 6. Si comparas la expresión JavaScript `"3" + 6`, el resultado es una cadena «36»; esto no cumple el contrato numérico. Revisa datos de origen y vuelve a ejecutar la prueba numérica.

**Si tu intento falla:** Un solo producto de todos los datos no suma dos pedidos; cero en vasos deja 10 de platos.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Declara nombre «pluma», precio 3 y cantidad 6, disponibilidad falsa; calcula total. Conserva tu predicción y registra qué ocurrió.
