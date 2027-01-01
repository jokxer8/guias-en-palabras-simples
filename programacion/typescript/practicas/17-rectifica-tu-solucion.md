# 17 · Rectifica tu solución

[← Capítulo](../capitulos/17-practicas-intermedias.md) · [Capítulos](../capitulos/README.md)

Consulta después del intento.

<details>
<summary>Reto Fácil · Respuesta y razonamiento</summary>

sin confirmar,llena,disponible,disponible. !r.plazas agrupa cero y null, corrige la primera comparación a ===null. Reintento {plazas:1}→disponible.

~~~typescript
interface Reserva { plazas: number | null }
function estado(r: Reserva): string {
    if (r.plazas === null) return "sin confirmar";
    if (r.plazas === 0) return "llena";
    return "disponible";
}
console.log(estado({plazas:null}), estado({plazas:0}), estado({plazas:3}), estado({plazas:6}));
~~~

</details>

<details>
<summary>Reto Intermedia · Respuesta y razonamiento</summary>

0:number|null, 'A':string|null, null:number|null. if (!a[0]) perdería 0; usa length. Reintenta ['','B']→cadena vacía, no null. Diagnóstico estático pendiente sin tsc.

~~~typescript
function primero<T>(a: T[]): T | null {
    if (a.length === 0) return null;
    return a[0];
}
console.log(primero([0,4]), primero(["A","B"]), primero<number>([]));
~~~

El argumento de tipo number permite declarar la intención incluso al proporcionar una lista vacía.

</details>

<details>
<summary>Reto Difícil · Respuesta y razonamiento</summary>

Para 0 y 3: 0,12 y 0,21; tercera 0,27. Si todas retornan 21 después de crear segunda, se compartió el precio. Guarda precio en this, verifica primera de nuevo→12. Reintenta precio2, unidades5→10.

~~~typescript
class Tarifa {
    precio: number;
    constructor(precio: number) { this.precio = precio; }
    importe(unidades: number): number { return unidades * this.precio; }
}
const a = new Tarifa(4);
const b = new Tarifa(7);
const c = new Tarifa(9);
console.log(a.importe(0),a.importe(3),b.importe(0),b.importe(3),c.importe(0),c.importe(3));
console.log(a.importe(3));
~~~

</details>

<details>
<summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h 0, pendiente de dato,2; 7 días null,0,3; 30 días 10,16,0.

</details>

**Nuevo intento:** aplica el cambio y conserva evidencia de autonomía y entorno.
