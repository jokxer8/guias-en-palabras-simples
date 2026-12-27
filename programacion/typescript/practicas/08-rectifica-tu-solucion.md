# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-genericos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
function primero<T>(a:T,b:T):T {
    return a;
}
console.log(primero<number>(3,9));
console.log(primero<string>("azul","verde"));
~~~
3 y azul. T es coherente dentro de cada llamada pero puede ser distinto entre llamadas.

**Si tu intento falla:** Retornar siempre el segundo contradice primero.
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

**Si tu intento falla:** Si devuelves reemplazo incluso en false, detectas el error en segundo caso.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
function ultimoSi<T>(a:T,b:T,activo:boolean):T {
    if (activo) {
        return b;
    }
    return a;
}
interface Ficha {nombre: string; cantidad: number}
const a: Ficha = {nombre:"A",cantidad:2};
const b: Ficha = {nombre:"B",cantidad:5};
console.log(ultimoSi<Ficha>(a,b,true).nombre);
console.log(ultimoSi<Ficha>(a,b,false).nombre);
console.log(ultimoSi<number>(3,7,true));
console.log(ultimoSi<number>(3,7,false));
~~~
Resultados B,A,7,3. Si siempre retorna b, caso inactivo falla en objeto y número. Prueba aparte `ultimoSi<number>(3,"7",true)`: tsc debe rechazar segundo argumento y no debes ejecutar JS antiguo. No es diagnóstico probado mediante Node solamente.

**Diagnóstico orientativo:** Una llamada mezcla valores y no hay diagnóstico en Node: confirma que estás usando tsc, no solo eliminación de tipos.

**Si tu intento falla:** Node puede quitar anotaciones sin comprobar tipos: registra diagnóstico real con tsc o pendiente.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Define primero<T> y prueba primero<number>(5,2) y primero<string>("A","B"). Conserva tu predicción y registra qué ocurrió.
