# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-funciones-y-retorno.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`function precioTotal(u:number,p:number):number {return u*p;}` devuelve 18 y 0.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~typescript
function tiempoTotal(minutos: number, dias: number): number {
    return minutos * dias;
}
const primero = tiempoTotal(15, 4);
console.log(primero);
console.log(tiempoTotal(10, 3));
console.log(tiempoTotal(0, 9));
~~~

Salidas esperadas: 60, 30 y 0. Si entregas texto en vez de número, el compilador estricto debe avisarte. No confundas comprobar tipos con comprobar la duración de una actividad.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Doce comprobaciones equivalentes de resultados JavaScript en V8 aislado entre los dos capítulos; las 12 pasaron. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

60+30=90, luego 60; la función retorna, no imprime, por lo que puede componerse.

**Diagnóstico orientativo:** El cálculo impreso da correcto pero la suma de llamadas falla: verifica `return`, no solo `console.log`.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
