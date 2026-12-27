# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-genericos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`function primero<T>(a:T,b:T):T{return a;}` conserva 3 y «azul» si son los primeros.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Mismo parámetro T conserva el objeto o número; compilación debe rechazar segundo texto explícito; ejecutar JS no prueba el rechazo.

**Diagnóstico orientativo:** Una llamada mezcla valores y no hay diagnóstico en Node: confirma que estás usando tsc, no solo eliminación de tipos.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
