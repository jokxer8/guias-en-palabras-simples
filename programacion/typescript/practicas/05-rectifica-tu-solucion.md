# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-funciones-y-retorno.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
function precioTotal(unidades: number, precio: number): number {
    return unidades * precio;
}
console.log(precioTotal(2,9));
console.log(precioTotal(0,9));
~~~
Devuelve 18 y 0; el console.log fuera demuestra que recibiste el valor.

**Si tu intento falla:** Si la función solo imprime, el llamador no recibe número.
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

**Si tu intento falla:** No sobrescribas fórmula al variar días; 60,30,0 proceden de misma regla.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
function minutos(sesiones: number, duracion: number): number {
    return sesiones * duracion;
}
console.log(minutos(3,20) + minutos(2,15));
console.log(minutos(3,20) + minutos(0,15));
~~~
90 y 60; los valores 60 y 30 se suman. Una función que solo imprime no entrega el retorno numérico para esta expresión; localiza return cuando la suma falla.

**Diagnóstico orientativo:** El cálculo impreso da correcto pero la suma de llamadas falla: verifica `return`, no solo `console.log`.

**Si tu intento falla:** Un void no es cantidad: cambia log por return y verifica suma 90.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Escribe función importe y prueba (3,4),(0,4). Conserva tu predicción y registra qué ocurrió.
