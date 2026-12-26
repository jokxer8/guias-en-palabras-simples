# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-objetos-e-interfaces.md) · [Capítulos](../capitulos/README.md)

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
