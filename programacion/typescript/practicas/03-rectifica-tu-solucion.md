# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-arrays-tuplas-y-literales.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
const datos: number[] = [8,1,3];
console.log(datos[0], datos[2]);
~~~
8 y 3; no uses índice 3, porque las posiciones comienzan en 0.

**Si tu intento falla:** Índice 3 queda fuera de tres posiciones; último es 2.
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

**Si tu intento falla:** La ficha no es otra cantidad: suman 3,2,7; 7 a cero da 5.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
const ficha: [string, number] = ["Norte",4];
const cantidades: number[] = [4,0,6];
const estado: "nuevo" = "nuevo";
console.log(ficha[0], ficha[1], estado);
console.log(cantidades[1], cantidades[0]+cantidades[1]+cantidades[2]);
cantidades[1] = 2;
console.log(cantidades[1], cantidades[0]+cantidades[1]+cantidades[2]);
~~~
Ficha Norte 4 nuevo; después 0 y suma 10; tras modificar, 2 y suma 12. Prueba por separado `const invalido: "nuevo" = "viejo";` en tsc o Playground: debe diagnosticarse; elimínalo antes de compilar caso válido. No trates un diagnóstico pendiente como prueba ejecutada.

**Diagnóstico orientativo:** Se pide la segunda cantidad y aparece la tercera: revisa índice y longitud, no el tipo a ciegas.

**Si tu intento falla:** No fuerces con una conversión de tipo: estado no permitido debe diagnosticarse en compilador.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Con [9,4,2], lee primera y tercera posiciones por índice. Conserva tu predicción y registra qué ocurrió.
