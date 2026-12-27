# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-genericos.md) · [Capítulos](../capitulos/README.md)

~~~typescript
function reemplazarSi<T>(original: T, reemplazo: T, corregir: boolean): T {
    if (corregir) {
        return reemplazo;
    }
    return original;
}
console.log(reemplazarSi<number>(10, 12, true));
console.log(reemplazarSi<number>(10, 12, false));
console.log(reemplazarSi<string>("abierto", "cerrado", true));
~~~
Esperas 12, 10 y cerrado. Cambia el último true a false y espera abierto. La llamada `reemplazarSi<number>(10, "doce", true)` es incompatible con el tipo number: compruébala por separado y luego elimínala.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Nueve comprobaciones equivalentes de resultados JavaScript en V8 aislado, todas correctas; no constituyen compilación TypeScript. Compilación, diagnósticos estáticos y Playground pendientes.
