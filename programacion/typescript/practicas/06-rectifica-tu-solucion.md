# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-objetos-e-interfaces.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
interface Material {nombre: string; cantidad: number}
const material: Material = {nombre:"Tiza", cantidad:3};
console.log(material.cantidad);
~~~
Devuelve 3. La interfaz exige la propiedad y su tipo; la variable material guarda los datos.

**Si tu intento falla:** Si escribes una propiedad distinta a cantidad, objeto no cumple contrato.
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

**Si tu intento falla:** No cambies minutos de la ficha para obtener 0: la función devuelve 0, el origen sigue 20.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
interface Prestamo {titulo: string; dias: number; devuelto: boolean}
function pendientes(p: Prestamo): number {
    if (p.devuelto) {
        return 0;
    }
    return p.dias;
}
const a: Prestamo = {titulo:"Sol",dias:5,devuelto:false};
const b: Prestamo = {titulo:"Sol",dias:5,devuelto:true};
const c: Prestamo = {titulo:"Río",dias:0,devuelto:false};
console.log(pendientes(a), pendientes(b), pendientes(c));
~~~
Resultados 5,0,0. Prueba aparte `const invalido: Prestamo = {titulo:"Sol",dias:"5",devuelto:false};`. string no cumple number; comprueba compilación y después restáuralo a 5. Una reserva devuelta conserva el dato original 5 aunque la función dé 0.

**Diagnóstico orientativo:** La ficha dice días como texto y el compilador protesta: revisa la declaración y el dato, no suprimas el error.

**Si tu intento falla:** La cadena "5" no es number; corrige tipo y no fuerces conversión solo para evitar diagnóstico.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Crea Material «Papel»,5 y muestra cantidad. Conserva tu predicción y registra qué ocurrió.
