# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-funciones-y-retorno.md) · [Capítulos](../capitulos/README.md)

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
