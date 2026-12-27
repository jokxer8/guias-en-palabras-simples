# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-objetos-e-interfaces.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`interface Material {nombre:string; cantidad:number}` y `const m:Material={nombre:"Tiza",cantidad:3};` muestran 3.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~typescript
interface Tarea {
    titulo: string;
    minutos: number;
    realizada: boolean;
}
function pendientes(t: Tarea): number {
    if (t.realizada) {
        return 0;
    }
    return t.minutos;
}
const leer: Tarea = { titulo: "Leer", minutos: 20, realizada: false };
const leida: Tarea = { titulo: "Leer", minutos: 20, realizada: true };
const revisar: Tarea = { titulo: "Revisar", minutos: 10, realizada: false };
console.log(pendientes(leer));
console.log(pendientes(leida));
console.log(pendientes(revisar));
~~~

Esperas 20, 0 y 10. Si falta realizada, o si se usa el texto "false" en lugar del valor lógico false, habrá una incompatibilidad que debe detectar la comprobación estática. La función no modifica los objetos.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Doce comprobaciones equivalentes de resultados JavaScript en V8 aislado entre los dos capítulos; las 12 pasaron. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Función de retorno numérico basada en el booleano: 5,0,0. Tipo comprueba la estructura, no reglas externas.

**Diagnóstico orientativo:** La ficha dice días como texto y el compilador protesta: revisa la declaración y el dato, no suprimas el error.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
