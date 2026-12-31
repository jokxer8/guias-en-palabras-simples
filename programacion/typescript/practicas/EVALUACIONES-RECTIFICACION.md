# Rectificación de evaluaciones · TypeScript desde cero

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

No consultes antes de resolver. Estos resultados son predicciones editoriales, no ejecución nueva.

<a id="modulo-1"></a>

## Módulo 1

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Revisar capítulo 04](../capitulos/04-condiciones-uniones-null-y-estrechamiento.md).

<details><summary>Revisión del caso Control de entregas</summary>

Total 24 y 0 al cambiar cantidad; segundo elemento 1; devuelve 0 y 10 para 0 y 5, aviso para null, cerrado como texto. Una condición basada en if (valor) descartaría 0 junto a null; comprueba ramas con igualdad y typeof. La asignación de texto a number debe producir diagnóstico con tsc; prueba en Playground/tsc, no basta Node.

Para repetir, usa "Cartón", cantidad 2, precio 9, lista [0,4,2] y unión 0,2,null,"cerrado"; anota comportamiento y compilación por separado. Registra evidencia observada o deja ejecución pendiente.

</details>

<a id="modulo-2"></a>

## Módulo 2

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Revisar capítulo 08](../capitulos/08-genericos.md).

<details><summary>Revisión del caso Reservas de material</summary>

Con tarifa 2 los cobros deben ser 10,0,0,16; con tarifa 3 A cuesta 15. La función separa la regla de confirmación de la multiplicación.

~~~typescript
interface Reserva {
    nombre: string;
    duracion: number;
    confirmada: boolean;
}
function cobrables(r: Reserva): number {
    if (r.confirmada) {
        return r.duracion;
    }
    return 0;
}
class Tarifa {
    precio: number;
    constructor(precio: number) {
        this.precio = precio;
    }
}
class Cobro {
    reserva: Reserva;
    tarifa: Tarifa;
    constructor(reserva: Reserva, tarifa: Tarifa) {
        this.reserva = reserva;
        this.tarifa = tarifa;
    }
    importe(): number {
        return cobrables(this.reserva) * this.tarifa.precio;
    }
}
function elegir<T>(original: T, reemplazo: T, usarCambio: boolean): T {
    if (usarCambio) {
        return reemplazo;
    }
    return original;
}
const a: Reserva = {nombre:"A", duracion:5, confirmada:true};
const b: Reserva = {nombre:"B", duracion:0, confirmada:true};
const c: Reserva = {nombre:"C", duracion:8, confirmada:false};
const d: Reserva = {nombre:"D", duracion:8, confirmada:true};
const tarifa = new Tarifa(2);
console.log(new Cobro(a, tarifa).importe());
console.log(new Cobro(b, tarifa).importe());
console.log(new Cobro(c, tarifa).importe());
console.log(new Cobro(d, tarifa).importe());
console.log(new Cobro(a, new Tarifa(3)).importe());
console.log(elegir<Reserva>(a,d,false).nombre);
console.log(elegir<Reserva>(a,d,true).nombre);
console.log(elegir<number>(5,7,false));
console.log(elegir<number>(5,7,true));
~~~

| Variante | Evidencia que no cumple |
|---|---|
| Retornar siempre duración en cobrables | C devolvería 16 en vez de 0 |
| Multiplicar siempre por 2 | A con tarifa 3 devolvería 10 en vez de 15 |
| Retornar siempre reemplazo | elegir(A,D,false) devolvería D en vez de A |
| Retornar siempre original | elegir(A,D,true) devolvería A en vez de D |

El selector T conserva el tipo, por lo que puedes obtener nombre del objeto retornado. Comprueba por separado una llamada incompatible `elegir<number>(5,"7",true)` con tsc sin ejecutar JS viejo; no afirmes diagnóstico de compilación si solo ejecutaste JavaScript.

Para repetir, usa E,2,true y F,4,false con tarifa 4 y el selector en ambos estados. Registra evidencia observada o deja ejecución pendiente.

</details>

<a id="modulo-3"></a>

## Módulo 3

[Regresar al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Revisar capítulo 12](../capitulos/12-dependencias-y-tipos-declarados.md).

<details><summary>Rectificación razonada, después del intento</summary>

La firma de tarifa es export function tarifa(n:number):number;. Usa import { tarifa } from "../lib/tarifa.js"; enum Estado { Abierto = "abierto", Cerrado = "cerrado" }; en cobrar primero if (estado === Estado.Cerrado) return "cerrado"; luego if (n === null) return "sin dato"; finalmente return String(tarifa(n)). Cinco salidas: "2", "14", "sin dato", "cerrado", "cerrado". Si usas !n, pierdes cero; si pruebas null antes de Cerrado, el último caso falla. tarifa("4") contradice el contrato, no genera salida nueva; omitir +2 da "0" y "12" sin romper el tipo. Restaura y verifica. Repasos: 8, luego 1 y 9, y comprobar typeof de la salida JS frente a la firma en .d.ts. Reintenta (1,Abierto)→5 y (0,Cerrado)→cerrado.

</details>

<a id="modulo-4"></a>

## Módulo 4

[Regresar al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-4) · [Revisar 15](../capitulos/15-depuracion-y-pruebas.md).

<details>
<summary>Rectificación razonada, después del intento</summary>

Totales 0 y 6, etiquetas iniciales Pendientes: 0 y Pendientes: 6, después Reservas: 0 y Reservas: 6. Solo asigna textContent si el elemento no es null. Regla false,true,true,true,false; mutante falla 6, restaura <=. Decorador de doble altera resultado para 6, no para 0: mixin de presentación basta. Un programa con tipo correcto puede fallar regla, y ejecutar Node sin tsc no prueba tipos. Repasos: Reservas: 3 (o etiqueta inicial si no cambió); elemento ausente no se modifica y total sigue 0; false,true,true,true,false, diagnóstico de tipo separado. Reintenta fichas 2 y 8; comprueba etiqueta nueva y total, y elemento presente/ausente.

</details>
